# Network Address Planner

Capacity-aware IPv4 VLSM allocator with reserved subnets.

**Python 3.10+ · No runtime dependencies · Offline-first · JSON / CSV / Markdown / HTML**

## Why use it?

Plan labeled subnet requests largest-first, skip reserved ranges, expose utilization and free capacity, detect overlap, and export gateway and usable host ranges.

## Quick start

```bash
git clone https://github.com/Madi007234/network-address-planner.git
cd network-address-planner
python app.py examples/sample.json
python app.py examples/sample.json --format html --output report.html
```

Open `report.html` in any browser. The report includes summary metrics and a searchable table; it requires no server or JavaScript libraries.

## Example input

```json
{
  "network": "10.20.0.0/24",
  "reserved": [
    "10.20.0.0/27"
  ],
  "segments": [
    {
      "name": "Students",
      "hosts": 60
    },
    {
      "name": "Staff",
      "hosts": 30
    },
    {
      "name": "Management",
      "hosts": 12
    }
  ]
}
```

## CLI reference

| Option | Purpose |
| --- | --- |
| `FILE` | JSON input with the structure shown above |
| `--format json\|csv\|markdown\|html` | Select format (default JSON) |
| `--output PATH` | Write locally instead of printing |
| `--strict` | Exit 2 when actionable findings exist; invalid input exits 1 |

## Architecture

```mermaid
flowchart LR
    A[JSON input] --> B[Domain validation]
    B --> C[Analysis engine]
    C --> D[Structured result]
    D --> E[JSON / CSV / Markdown / HTML]
```

`app.py` handles arguments, `network_address_planner/engine.py` owns domain rules, `reporting.py` renders results, and `tests/` exercises correctness and failure cases.

## Example report

[Open the generated demonstration report](examples/demo.html) (download and open locally). All example data is synthetic.

## Development

```bash
python -m unittest discover -s tests -v
```

## Assumptions and limitations

Conventional LAN addressing reserves network and broadcast addresses; /31 point-to-point and /32 assignments are not modeled. Largest-first allocation is deterministic, not a global optimization solver.

## Contributing

Open an issue describing a reproducible example, expected result, and actual result. Add a test for domain changes; never include credentials or private data.

## Project status

Version 0.2.0 is an educational, AI-assisted portfolio prototype. It is not a certified or production-grade product. Test on representative inputs before use.
