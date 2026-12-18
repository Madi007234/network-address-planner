# Network Address Planner

[Инструкция на русском](docs/README.ru.md)

Plan IPv4 subnets from a parent block and expected host counts. The planner skips reserved ranges and lists the free space as CIDR blocks, so you can see what will fit later.

## Run on your computer

Install Python 3.10 or newer. There are no runtime packages to install. Download the repository as a ZIP and extract it, or clone it:

```bash
git clone https://github.com/Madi007234/network-address-planner.git
cd network-address-planner
```

Run these commands from the folder that contains `app.py`.

### Windows (PowerShell)

```powershell
py -3 --version
py -3 app.py examples/sample.json
py -3 app.py examples/sample.json --format html --output report.html
```

If `py` is not available, use `python` and check its version first.

### Linux and macOS

```bash
python3 --version
python3 app.py examples/sample.json
python3 app.py examples/sample.json --format html --output report.html
```

Open `report.html` in a browser. It is a local file, so no server is needed.

## Read the results

The JSON report includes `free_subnets`, which excludes your reservations and planned allocations. The HTML report shows the largest remaining block and its usable LAN host count. CSV remains a table of assigned segments.

Options: `--format json|csv|markdown|html`, `--output PATH` and `--strict`. The default is JSON printed to the terminal. Invalid input exits with code 1. In strict mode, actionable findings exit with code 2.

## Run the tests

Windows: `py -3 -m unittest discover -s tests -v`

Linux and macOS: `python3 -m unittest discover -s tests -v`

GitHub Actions installs the package and runs the tests on Windows, Ubuntu and macOS with Python 3.10 and 3.13.

## Limits

This is a largest-first planner for conventional IPv4 LANs. It does not allocate /31 or /32 segments, apply configurations, or guarantee an optimal layout.
