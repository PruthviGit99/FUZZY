Let's make FUZZY's README look like a proper open-source security project: professional, visually strong, easy to understand, and ready for GitHub.

I'll include the features you've implemented, installation, usage, filters, verbose mode, output formats, examples, project structure, testing, author credit, and responsible-use policy.

One important detail: your current engine enforces localhost and loopback-only validation, so the README will accurately describe that restriction rather than advertise public-target scanning.

Replace your existing README.md with this:

Writing

FUZZY

Find What Others Don't See.

Fast. Precise. Relentless.

An asynchronous web content discovery and directory fuzzing tool built with Python. Designed for speed, controlled concurrency, real-time visibility, and clean result reporting.

<p align="center">

!Python !Version !Async !CLI !License

</p>

<p align="center"> <b>Developed by Pruthvi</b><br> <a href="https://github.com/PruthviGit99">github.com/PruthviGit99</a> </p>

What is FUZZY?

FUZZY is an asynchronous web content discovery tool that helps identify accessible paths and resources in authorized local laboratory environments.

Instead of checking paths sequentially, FUZZY uses asynchronous request scheduling to process multiple requests concurrently.

It provides:

- Asynchronous HTTP request processing.
- Configurable concurrency.
- Real-time verbose output.
- Color-coded HTTP status codes.
- Custom wordlists and extensions.
- Response filtering.
- JSON, JSONL, and CSV reporting.
- Request timeout and rate control.
- Redirect detection without automatically following redirects.
- Bounded request queues for controlled resource usage.

The goal: Make web content discovery faster, easier to monitor, and easier to analyze.

Features

Feature | Description
Async Engine | Concurrent HTTP request processing
Live Output | See completed requests immediately with -v
Colorized Status | Easily distinguish HTTP response categories
Custom Wordlists | Use one or multiple wordlists
Extension Support | Generate extension-based path variations
Status Filtering | Include or exclude HTTP status codes
Size Filtering | Filter responses by minimum or maximum size
Content-Type Filtering | Match response content types
Custom Headers | Configure additional HTTP headers
Concurrency Control | Configure workers and per-host limits
Rate Control | Set an optional request interval
Multiple Reports | JSON, JSONL, and CSV
Redirect Detection | Report redirects without following them

Preview

Example output from a discovery session:

text

Target: http://127.0.0.1:8000/FUZZ
Method: GET
Wordlists: 1

200       275   0.034s http://127.0.0.1:8000/robots.txt
301       795   0.041s http://127.0.0.1:8000/test
404     12696   0.052s http://127.0.0.1:8000/login
200      6250   0.067s http://127.0.0.1:8000/sitemap.xml

       FUZZY — Discovery Summary

┏━━━━━━━━━━━━━━┳━━━━━━━━┓
┃ Metric       ┃ Value  ┃
┡━━━━━━━━━━━━━━╇━━━━━━━━┩
│ Completed    │     12 │
│ Failed       │      0 │
│ Findings     │     12 │
│ Elapsed      │  2.20s │
│ Requests/sec │   5.47 │
└──────────────┴────────┘

Report saved: fuzzy-results.json


Illustrative output.

Installation

Requirements

- Python 3.13+
- pip
- Git

Clone the repository

bash

git clone https://github.com/PruthviGit99/FUZZY.git

cd FUZZY


Create a virtual environment

bash

python -m venv .venv


Activate it:

Linux / macOS

bash

source .venv/bin/activate


Windows

powershell

.venv\Scripts\activate


Install dependencies

bash

pip install -r requirements.txt


Install FUZZY

bash

pip install -e .


Verify installation

bash

fuzzy --version


bash

fuzzy --help


Quick Start

FUZZY currently operates in authorized localhost and loopback laboratory mode.

Start a local test server:

bash

python -m http.server 8000


Run FUZZY:

bash

fuzzy \
-u http://127.0.0.1:8000/FUZZ \
-w words.txt \
-v


Replace words.txt with your own wordlist.

Usage

General syntax:

bash

fuzzy -u URL -w WORDLIST [OPTIONS]


Basic discovery

bash

fuzzy -u http://127.0.0.1:8000/FUZZ -w words.txt


Verbose mode

bash

fuzzy -u http://127.0.0.1:8000/FUZZ -w words.txt -v


Displays individual completed HTTP requests in real time.

Multiple verbosity levels

bash

fuzzy -u http://127.0.0.1:8000/FUZZ -w words.txt -vv


Note: Additional debug-level output is a planned enhancement unless explicitly implemented.

Quiet mode

bash

fuzzy -u http://127.0.0.1:8000/FUZZ -w words.txt -q


Multiple wordlists

bash

fuzzy \
-u http://127.0.0.1:8000/FUZZ \
-w words.txt \
-w extensions.txt


Custom placeholder

bash

fuzzy \
-u http://127.0.0.1:8000/INJECT \
-w words.txt \
-p INJECT


Filtering

FUZZY supports several response filters to make results easier to analyze.

Include specific status codes

bash

fuzzy -u http://127.0.0.1:8000/FUZZ \
-w words.txt \
--status 200,301,403


Exclude status codes

bash

fuzzy -u http://127.0.0.1:8000/FUZZ \
-w words.txt \
--exclude-status 404,500


Minimum response size

bash

--min-size 100


Maximum response size

bash

--max-size 5000


Content-Type filtering

bash

--content-type text/html,application/json


Combined filtering

bash

fuzzy \
-u http://127.0.0.1:8000/FUZZ \
-w words.txt \
--status 200,301,403 \
--exclude-status 404 \
--min-size 100 \
--max-size 5000 \
--content-type text/html


Extensions

Generate extension-based variations:

bash

fuzzy \
-u http://127.0.0.1:8000/FUZZ \
-w words.txt \
-e php,html,txt


This allows FUZZY to test extension variations generated from your wordlist.

Performance Configuration

FUZZY provides configurable concurrency and request controls.

Option | Description | Default
-t | Concurrent workers | 10
--per-host | Per-host concurrency | 5
--timeout | Request timeout | 10 seconds
--queue-size | Maximum queued work | 100
--interval | Delay between requests | 0

Example:

bash

fuzzy \
-u http://127.0.0.1:8000/FUZZ \
-w words.txt \
-t 20 \
--per-host 10 \
--timeout 15 \
--queue-size 200


HTTP Configuration

HTTP methods

bash

-m GET


Or:

bash

-m HEAD


Custom headers

bash

--header "Authorization: Bearer TOKEN"


Multiple headers can be supplied using repeated arguments.

Custom User-Agent

bash

--user-agent "MyCustomAgent/1.0"


Output Formats

FUZZY supports three report formats.

JSON

bash

--format json -o results.json


JSON Lines

bash

--format jsonl -o results.jsonl


CSV

bash

--format csv -o results.csv


Default output:

bash

fuzzy-results.json


Display Options

Option | Description
-v | Show completed requests in real time
-q | Quiet output
--silent | Suppress banner and progress output
--no-color | Disable terminal colors
--no-animation | Disable startup animation

Available Modules

List available modules:

bash

fuzzy --list-modules


Currently listed:

- directories
- extensions
- recursive

Project Structure

text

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
│   │
│   └── ui/
│       ├── banner.py
│       └── dashboard.py
│
├── tests/
│   ├── test_cli.py
│   ├── test_engine.py
│   ├── test_filters.py
│   ├── test_validators.py
│   └── test_wordlist.py
│
├── docs/
├── examples/
├── CHANGELOG.md
├── CONTRIBUTING.md
├── LICENSE
├── pyproject.toml
├── requirements.txt
├── SECURITY.md
└── README.md


Technology Stack

- Python — Core implementation.
- asyncio — Asynchronous execution.
- aiohttp — HTTP client.
- Rich — Terminal interface and formatting.
- pytest — Automated testing.
- Ruff — Linting and formatting.
- mypy — Static type checking.

Development and Testing

Clone the repository and install development dependencies as configured in the project.

Run the test suite:

bash

python -m pytest -v


Run Ruff:

bash

ruff check .


Check formatting:

bash

ruff format --check .


Run type checking:

bash

mypy fuzzy


Current test status

The project has a test suite containing 20 tests.

Previously verified:

- 20 tests passed.
- Ruff checks passed.
- Formatting checks passed.
- mypy reported no issues across 15 source files.

Security and Authorized Usage

FUZZY is currently configured for localhost and loopback laboratory testing only.

The target validation layer rejects non-loopback destinations and validates substituted URLs before requests are made.

Use FUZZY only against systems you own or have explicit authorization to test.

Do not attempt to bypass its safety restrictions or use it for unauthorized discovery.

For security concerns, please refer to SECURITY.md.

Roadmap

Potential future improvements:

- [ ]Live progress dashboard.
- [ ]Animated request statistics.
- [ ]Advanced response comparison.
- [ ]Smart response-size filtering.
- [ ]Recursive discovery improvements.
- [ ]Enhanced error reporting.
- [ ]Improved terminal visualization.
- [ ]Additional export formats.
- [ ]More comprehensive test coverage.
- [ ]Improved documentation.

Contributing

Contributions, suggestions, and bug reports are welcome.

1. Fork the repository.
2. Create a feature branch.
3. Make your changes.
4. Run the test suite.
5. Submit a pull request.

Please read CONTRIBUTING.md before contributing.

License

FUZZY is distributed under the MIT License.

See LICENSE for details.

Author

Pruthvi

Developer of FUZZY.

- GitHub: https://github.com/PruthviGit99

<p align="center">

FUZZY

FIND WHAT OTHERS DON'T SEE.

FAST. PRECISE. RELENTLESS.

— By Pruthvi

</p>
