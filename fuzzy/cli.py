"""FUZZY command-line interface."""

import argparse
import asyncio
import sys
from collections.abc import AsyncIterator
from pathlib import Path

from rich.console import Console
from rich.text import Text

from fuzzy import __version__
from fuzzy.config import ScanConfig
from fuzzy.engine import FuzzyEngine
from fuzzy.filters import FilterConfig
from fuzzy.models import Finding
from fuzzy.reporter import Reporter
from fuzzy.ui.banner import show_banner
from fuzzy.ui.dashboard import show_summary
from fuzzy.wordlist import iter_extensions, iter_wordlist


def build_parser() -> argparse.ArgumentParser:
    """Build the argument parser."""

    parser = argparse.ArgumentParser(
        prog="fuzzy",
        description=(
            "\n"
            "FUZZY - Find What Others Don't See.\n"
            "Fast. Precise. Relentless.\n\n"
            "Asynchronous Web Content Discovery Tool\n"
            "Authorized Local Laboratory Testing Only.\n"
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=(
            "\n"
            "EXAMPLES:\n"
            "  fuzzy -u http://127.0.0.1:8000/FUZZ -w words.txt\n"
            "  fuzzy -u http://127.0.0.1:8000/FUZZ -w words.txt -v\n"
            "  fuzzy -u http://127.0.0.1:8000/FUZZ -w words.txt -vv\n"
            "  fuzzy -u http://127.0.0.1:8000/FUZZ -w words.txt "
            "--status 200,301\n"
            "  fuzzy -u http://127.0.0.1:8000/FUZZ -w words.txt "
            "-e php,html\n\n"
            "DISPLAY MODES:\n"
            "  Default       Normal scan output\n"
            "  -v            Real-time request results\n"
            "  -vv           Detailed debug output\n"
            "  -q            Discovered results only\n"
            "  --silent      Suppress banner and progress\n\n"
            "FILTERING:\n"
            "  --status      Include HTTP status codes\n"
            "  --exclude-status  Exclude HTTP status codes\n"
            "  --min-size    Minimum response size\n"
            "  --max-size    Maximum response size\n"
            "  --content-type  Match content type\n\n"
            "Developed by Pruthvi\n"
            "GitHub: github.com/PruthviGit99\n"
        ),
    )

    verbosity = parser.add_mutually_exclusive_group()

    verbosity.add_argument(
        "-v",
        "--verbose",
        action="count",
        default=0,
        help="Show individual HTTP request results in real time.",
    )

    verbosity.add_argument(
        "-q",
        "--quiet",
        action="store_true",
        help="Show only discovered results.",
    )

    parser.add_argument(
        "--silent",
        action="store_true",
        help="Suppress banner and progress output.",
    )

    parser.add_argument("-u", "--url", help="Local lab URL template.")
    parser.add_argument("-w", "--wordlist", action="append", default=[])
    parser.add_argument("-p", "--placeholder", default="FUZZ")

    parser.add_argument("-t", "--threads", type=int, default=10)
    parser.add_argument("--per-host", type=int, default=5)
    parser.add_argument("--timeout", type=float, default=10)
    parser.add_argument("--queue-size", type=int, default=100)
    parser.add_argument("--interval", type=float, default=0)

    parser.add_argument("-m", "--method", choices=["GET", "HEAD"], default="GET")

    parser.add_argument("-e", "--extensions", default="")
    parser.add_argument("--status", default="")
    parser.add_argument("--exclude-status", default="")

    parser.add_argument("--min-size", type=int)
    parser.add_argument("--max-size", type=int)
    parser.add_argument("--content-type", default="")

    parser.add_argument("--header", action="append", default=[])
    parser.add_argument("--user-agent", default="FUZZY/1.0")

    parser.add_argument(
        "--format",
        choices=["json", "jsonl", "csv"],
        default="json",
    )
    parser.add_argument("-o", "--output", default="fuzzy-results.json")

    parser.add_argument("--no-color", action="store_true")
    parser.add_argument("--no-animation", action="store_true")

    parser.add_argument("--version", action="version", version=f"FUZZY {__version__}")

    parser.add_argument("--list-modules", action="store_true")

    return parser


def parse_codes(value: str) -> set[int]:
    """Parse comma-separated HTTP status codes."""

    if not value.strip():
        return set()

    try:
        codes = {int(item.strip()) for item in value.split(",")}
    except ValueError as exc:
        raise ValueError("Invalid HTTP status code list.") from exc

    if any(code < 100 or code > 599 for code in codes):
        raise ValueError("HTTP status codes must be between 100 and 599.")

    return codes


def parse_headers(values: list[str]) -> dict[str, str]:
    """Parse HTTP header arguments."""

    headers: dict[str, str] = {}

    for value in values:
        if ":" not in value:
            raise ValueError(f"Invalid header: {value}")

        key, content = value.split(":", 1)
        key = key.strip()

        if not key or "\r" in value or "\n" in value:
            raise ValueError("Invalid HTTP header.")

        headers[key] = content.strip()

    return headers


async def async_words(
    paths: list[Path],
    extensions: list[str],
) -> AsyncIterator[str]:
    """Adapt a streaming wordlist iterator to asynchronous scheduling."""

    iterator = iter_wordlist(paths)

    if extensions:
        iterator = iter_extensions(iterator, extensions)

    for word in iterator:
        yield word


async def run_scan(args: argparse.Namespace) -> int:
    """Run one local laboratory scan."""

    console = Console(no_color=args.no_color)

    if not args.url:
        raise ValueError("--url is required.")

    if not args.wordlist:
        raise ValueError("--wordlist is required.")

    paths = [Path(value) for value in args.wordlist]

    for path in paths:
        if not path.is_file():
            raise FileNotFoundError(str(path))

    extensions = [
        value.strip() for value in args.extensions.split(",") if value.strip()
    ]

    config = ScanConfig(
        concurrency=args.threads,
        per_host_concurrency=args.per_host,
        timeout=args.timeout,
        queue_size=args.queue_size,
        method=args.method,
        request_interval=args.interval,
        user_agent=args.user_agent,
        headers=parse_headers(args.header),
    )

    filters = FilterConfig(
        include_status=parse_codes(args.status),
        exclude_status=parse_codes(args.exclude_status),
        min_size=args.min_size,
        max_size=args.max_size,
        include_content_types=tuple(
            value.strip() for value in args.content_type.split(",") if value.strip()
        ),
    )

    engine = FuzzyEngine(config, filters)

    if not args.no_animation:
        show_banner(console)

    console.print("[yellow]AUTHORIZED LAB MODE: localhost and loopback only[/yellow]")

    console.print(f"[cyan]Target:[/cyan] {args.url}")
    console.print(f"[cyan]Method:[/cyan] {args.method}")
    console.print(f"[cyan]Wordlists:[/cyan] {len(paths)}")

    def live_result(item: Finding) -> None:
        if not args.verbose:
            return

        if item.status is None:
            color = "bright_red"
            status = "ERR"
        elif 200 <= item.status < 300:
            color = "bright_green"
            status = str(item.status)
        elif 300 <= item.status < 400:
            color = "bright_cyan"
            status = str(item.status)
        elif 400 <= item.status < 500:
            color = "bright_yellow"
            status = str(item.status)
        else:
            color = "bright_red"
            status = str(item.status)

        line = Text()
        line.append(f"{status:<5}", style=f"bold {color}")
        line.append(f"{item.response_size:>8} ")
        line.append(f"{item.response_time:>7.3f}s ", style="dim")
        line.append(item.url, style="cyan")

        if item.error:
            line.append(f" [{item.error}]", style="red")

        console.print(line)

    await engine.scan(
        args.url,
        async_words(paths, extensions),
        placeholder=args.placeholder,
        on_result=live_result if args.verbose else None,
    )

    if args.format == "json":
        Reporter.write_json(engine.results, Path(args.output))
    elif args.format == "jsonl":
        Reporter.write_jsonl(engine.results, Path(args.output))
    else:
        Reporter.write_csv(engine.results, Path(args.output))

    if not args.verbose and not args.quiet and not args.silent:
        Reporter.write_terminal(engine.results, sys.stdout)

    show_summary(console, engine.statistics, engine.results)

    console.print(f"[green]Report saved:[/green] {args.output}")

    return 0


def main() -> None:
    """CLI entry point."""

    parser = build_parser()
    args = parser.parse_args()

    if args.list_modules:
        print("directories\nextensions\nrecursive")
        return

    try:
        exit_code = asyncio.run(run_scan(args))
    except KeyboardInterrupt:
        print("\n[!] Scan interrupted.", file=sys.stderr)
        exit_code = 130
    except (ValueError, OSError) as exc:
        print(f"[!] {exc}", file=sys.stderr)
        exit_code = 2

    raise SystemExit(exit_code)


if __name__ == "__main__":
    main()
