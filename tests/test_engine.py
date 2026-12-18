import unittest
from network_address_planner.engine import analyze
from network_address_planner.reporting import render_html


class VLSMTests(unittest.TestCase):
    def test_reserved(self):
        r=analyze({"network":"10.0.0.0/24","reserved":["10.0.0.0/26"],"segments":[{"name":"A","hosts":60}]})
        self.assertEqual(r["rows"][0]["network"],"10.0.0.64/26")
    def test_exhaustion(self):
        with self.assertRaises(ValueError):analyze({"network":"10.0.0.0/30","segments":[{"name":"A","hosts":3}]})
    def test_overlap(self):
        with self.assertRaises(ValueError):analyze({"network":"10.0.0.0/24","reserved":["10.0.0.0/26","10.0.0.0/27"],"segments":[]})
