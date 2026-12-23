<div align="center">

# FUZZY

### Asynchronous Web Content Discovery Tool

[![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
[![AsyncIO](https://img.shields.io/badge/Engine-asyncio%20%2F%20aiohttp-00ADD8?style=flat-square)](https://docs.aiohttp.org/)
[![License](https://img.shields.io/badge/License-See%20LICENSE-blue?style=flat-square)](LICENSE)

*Find What Others Don't See.*

Developed by **Pruthvi** · [GitHub (@PruthviGit99)](https://github.com/PruthviGit99)

</div>

---

**FUZZY** is a Python-based asynchronous web content discovery tool designed to identify accessible resources, directories, and files through configurable wordlists. It combines concurrent HTTP requests, flexible response filtering, and structured reporting to make content discovery fast and easy to analyze.

## Features

- **Asynchronous Engine** – Concurrent HTTP requests powered by `asyncio` and `aiohttp`.
- **Wordlist Support** – Load one or multiple wordlists in a single scan.
- **Extension Discovery** – Append extensions such as `.php`, `.html`, and `.txt`.
- **Response Filtering** – Filter results by HTTP status, response size, and content type.
- **Concurrency Control** – Configure global and per-host request concurrency.
- **Custom Headers** – Supply custom HTTP headers and `User-Agent` values.
- **HTTP Methods** – Supports `GET` and `HEAD`.
- **Redirect Handling** – Reports redirects without automatically following them.
- **Multiple Output Formats** – Export results as JSON, JSONL, or CSV.
- **Rich Terminal Interface** – Colored output, terminal tables, and scan summaries.
- **Configurable Requests** – Adjust timeouts, queue sizes, and request intervals.

---

## Installation

### Requirements

- Python 3.11+
- `pip`

### Clone the Repository

```bash
git clone [https://github.com/PruthviGit99/FUZZY.git](https://github.com/PruthviGit99/FUZZY.git)
cd FUZZY

```

### Create a Virtual Environment

```bash
python -m venv .venv

```

Activate it:

**Linux / macOS**

```bash
source .venv/bin/activate

```

**Windows (PowerShell)**

```powershell
.venv\Scripts\activate

```

### Install Dependencies

```bash
pip install -r requirements.txt
pip install -e .

```

Verify the installation:

```bash
fuzzy --version

```

---

## Usage

FUZZY uses a URL template containing the `FUZZ` placeholder.

**Basic syntax:**

```bash
fuzzy -u [http://127.0.0.1:8000/FUZZ](http://127.0.0.1:8000/FUZZ) -w words.txt

```

### Basic Discovery

```bash
fuzzy \
  -u [http://127.0.0.1:8000/FUZZ](http://127.0.0.1:8000/FUZZ) \
  -w /path/to/wordlist.txt

```

### Multiple Wordlists

```bash
fuzzy \
  -u [http://127.0.0.1:8000/FUZZ](http://127.0.0.1:8000/FUZZ) \
  -w directories.txt \
  -w common.txt

```

### Extension Discovery

```bash
fuzzy \
  -u [http://127.0.0.1:8000/FUZZ](http://127.0.0.1:8000/FUZZ) \
  -w words.txt \
  -e php,html,txt

```

### Custom HTTP Method

```bash
fuzzy -u [http://127.0.0.1:8000/FUZZ](http://127.0.0.1:8000/FUZZ) -w words.txt -m HEAD

```

---

## Response Filtering

FUZZY includes configurable response filters to help narrow down discovery results.

| Option | Description |
| --- | --- |
| `--status` | Include specific HTTP status codes |
| `--exclude-status` | Exclude specific HTTP status codes |
| `--min-size` | Minimum response size |
| `--max-size` | Maximum response size |
| `--content-type` | Filter by response content type |

### Examples

Include selected status codes:

```bash
--status 200,301,302

```

Exclude unwanted responses:

```bash
--exclude-status 404,403

```

Filter by response size:

```bash
--min-size 100 --max-size 5000

```

Filter by content type:

```bash
--content-type text/html,application/json

```

Combine filters:

```bash
fuzzy \
  -u [http://127.0.0.1:8000/FUZZ](http://127.0.0.1:8000/FUZZ) \
  -w words.txt \
  --status 200,301 \
  --min-size 100 \
  --content-type text/html

```

---

## Performance Configuration

| Option | Default | Description |
| --- | --- | --- |
| `-t, --threads` | `10` | Concurrent workers |
| `--per-host` | `5` | Per-host concurrency limit |
| `--timeout` | `10` | Request timeout in seconds |
| `--queue-size` | `100` | Maximum scheduler queue size |
| `--interval` | `0` | Delay between requests |
| `-m, --method` | `GET` | HTTP method |

Example:

```bash
fuzzy \
  -u [http://127.0.0.1:8000/FUZZ](http://127.0.0.1:8000/FUZZ) \
  -w words.txt \
  -t 20 \
  --per-host 10 \
  --timeout 15

```

---

## Custom Headers

```bash
fuzzy \
  -u [http://127.0.0.1:8000/FUZZ](http://127.0.0.1:8000/FUZZ) \
  -w words.txt \
  --header "Authorization: Bearer TOKEN" \
  --header "Accept: application/json" \
  --user-agent "CustomAgent/1.0"

```

---

## Output Formats

| Format | Description |
| --- | --- |
| `json` | Structured JSON report |
| `jsonl` | One JSON object per line |
| `csv` | Spreadsheet-compatible output |

Choose a format using `--format`:

```bash
# JSON
fuzzy -u [http://127.0.0.1:8000/FUZZ](http://127.0.0.1:8000/FUZZ) -w words.txt --format json -o results.json

# JSONL
fuzzy -u [http://127.0.0.1:8000/FUZZ](http://127.0.0.1:8000/FUZZ) -w words.txt --format jsonl -o results.jsonl

# CSV
fuzzy -u [http://127.0.0.1:8000/FUZZ](http://127.0.0.1:8000/FUZZ) -w words.txt --format csv -o results.csv

```

---

## Command Reference

```text
usage: fuzzy [options]

Required:
  -u, --url URL             URL template containing FUZZ
  -w, --wordlist WORDLIST   Wordlist file (repeatable)

Discovery:
  -p, --placeholder TEXT    Custom URL placeholder
  -m, --method METHOD       GET or HEAD
  -e, --extensions LIST     Extensions separated by commas

Performance:
  -t, --threads NUMBER      Concurrent workers
  --per-host NUMBER         Per-host concurrency
  --timeout SECONDS         Request timeout
  --queue-size NUMBER       Scheduler queue size
  --interval SECONDS        Request interval

Filtering:
  --status CODES            Include status codes
  --exclude-status CODES    Exclude status codes
  --min-size SIZE           Minimum response size
  --max-size SIZE           Maximum response size
  --content-type TYPES      Content-type filter

HTTP:
  --header HEADER           Custom HTTP header
  --user-agent AGENT        Custom User-Agent

Reporting:
  --format FORMAT           json, jsonl, csv
  -o, --output FILE         Output filename

Terminal:
  --no-color                Disable terminal colors
  --no-animation            Disable banner animation
  -h, --help                Display help
  --version                 Display version
  --list-modules            List available modules

```

---

## Project Structure

```text
FUZZY/
│
├── fuzzy/
│   ├── __init__.py
│   ├── cli.py
│   ├── config.py
│   ├── engine.py
│   ├── exceptions.py
│   ├── filters.py
│   ├── models.py
│   ├── reporter.py
│   ├── scheduler.py
│   ├── validators.py
│   ├── wordlist.py
│   │
│   └── ui/
│       ├── banner.py
│       └── dashboard.py
│
├── tests/
├── docs/
├── examples/
├── CHANGELOG.md
├── CONTRIBUTING.md
├── LICENSE
├── SECURITY.md
├── pyproject.toml
├── requirements.txt
└── README.md

```

---

## Development & Testing

Install development dependencies:

```bash
pip install -e ".[dev]"

```

Run tests:

```bash
python -m pytest -v

```

Run lint checks:

```bash
ruff check .

```

Check formatting:

```bash
ruff format --check .

```

Run static type checking:

```bash
mypy fuzzy

```

---

## Security & Responsible Usage

FUZZY is intended for authorized security testing and controlled laboratory environments.

* Only test systems you own or have explicit permission to assess.
* Respect network policies and service availability.
* Configure concurrency and request intervals responsibly.
* Avoid disrupting production services.

> **Current target validation:** The supplied implementation restricts targets to localhost and loopback addresses.

See [SECURITY.md](SECURITY.md) for security-related information.

---

## Contributing

Contributions, bug reports, and suggestions are welcome. Please read [CONTRIBUTING.md](CONTRIBUTING.md) before submitting changes.

## License

This project is distributed under the license specified in [LICENSE](https://www.google.com/search?q=LICENSE).

---

**FUZZY**
*Find What Others Don't See.*

Developed by **Pruthvi** · [GitHub](https://www.google.com/search?q=https://github.com/PruthviGit99/FUZZY)
