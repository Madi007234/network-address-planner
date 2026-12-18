from ipaddress import IPv4Network
import json
from pathlib import Path
import subprocess
import sys
import unittest

from network_address_planner.engine import analyze


class FreeSpaceTests(unittest.TestCase):
    def test_free_subnets_never_include_allocations_or_reservations(self):
        reserved = ["10.0.0.0/27", "10.0.0.128/26"]
        result = analyze({
            "network": "10.0.0.0/24",
            "reserved": reserved,
            "segments": [{"name": "Lab", "hosts": 60}],
        })
        self.assertEqual(result["free_subnets"], ["10.0.0.32/27", "10.0.0.192/26"])
        free = [IPv4Network(item) for item in result["free_subnets"]]
        occupied = [IPv4Network(item) for item in reserved + [result["rows"][0]["network"]]]
        self.assertTrue(all(not f.overlaps(o) for f in free for o in occupied))
        self.assertEqual(sum(net.num_addresses for net in free), result["metrics"]["free_addresses"])
        self.assertEqual(result["metrics"]["largest_free_lan_hosts"], 62)

    def test_fully_reserved_parent_has_no_free_block(self):
        result = analyze({"network": "10.0.0.0/24", "reserved": ["10.0.0.0/24"], "segments": []})
        self.assertEqual(result["free_subnets"], [])
        self.assertEqual(result["metrics"]["free_blocks"], 0)
        self.assertIsNone(result["metrics"]["largest_free_block"])
        self.assertEqual(result["metrics"]["largest_free_lan_hosts"], 0)

    def test_full_universe_does_not_enumerate_addresses(self):
        result = analyze({"network": "0.0.0.0/0", "segments": []})
        self.assertEqual(result["free_subnets"], ["0.0.0.0/0"])
        self.assertEqual(result["metrics"]["free_addresses"], 2**32)

    def test_largest_block_breaks_ties_by_address(self):
        result = analyze({
            "network": "10.0.0.0/28",
            "reserved": ["10.0.0.4/30", "10.0.0.12/30"],
            "segments": [],
        })
        self.assertEqual(result["free_subnets"], ["10.0.0.0/30", "10.0.0.8/30"])
        self.assertEqual(result["metrics"]["largest_free_block"], "10.0.0.0/30")

    def test_cli_sample_contains_exported_capacity(self):
        root = Path(__file__).resolve().parents[1]
        result = subprocess.run(
            [sys.executable, "app.py", "examples/sample.json"], cwd=root,
            capture_output=True, text=True, check=True,
        )
        parsed = json.loads(result.stdout)
        self.assertTrue(parsed["free_subnets"])
        self.assertEqual(len(parsed["free_subnets"]), parsed["metrics"]["free_blocks"])
