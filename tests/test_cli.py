"""CLI tests."""

from fuzzy.cli import build_parser, parse_codes


def test_cli_arguments():
    parser = build_parser()

    args = parser.parse_args(
        [
            "-u",
            "http://localhost:8000/FUZZ",
            "-w",
            "words.txt",
            "-t",
            "5",
        ]
    )

    assert args.threads == 5
    assert args.placeholder == "FUZZ"


def test_status_parsing():
    assert parse_codes("200,301,403") == {200, 301, 403}


def test_empty_status():
    assert parse_codes("") == set()
