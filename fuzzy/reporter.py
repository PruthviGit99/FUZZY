"""Machine-readable and human-readable reporting."""

import csv
import json
from pathlib import Path
from typing import TextIO

from fuzzy.models import Finding


class Reporter:
    """Export discovery findings."""

    @staticmethod
    def write_json(
        findings: list[Finding],
        path: Path,
    ) -> None:
        """Write a JSON report."""

        payload = [item.to_dict() for item in findings]
        path.write_text(
            json.dumps(payload, indent=2),
            encoding="utf-8",
        )

    @staticmethod
    def write_jsonl(
        findings: list[Finding],
        path: Path,
    ) -> None:
        """Write JSON Lines."""

        with path.open("w", encoding="utf-8") as stream:
            for finding in findings:
                stream.write(json.dumps(finding.to_dict()) + "\n")

    @staticmethod
    def write_csv(
        findings: list[Finding],
        path: Path,
    ) -> None:
        """Write CSV output."""

        fields = (
            list(findings[0].to_dict())
            if findings
            else [
                "target",
                "url",
                "status",
                "response_size",
                "content_length",
                "content_type",
                "response_time",
                "redirect",
                "timestamp",
                "error",
            ]
        )

        with path.open("w", newline="", encoding="utf-8") as stream:
            writer = csv.DictWriter(stream, fieldnames=fields)
            writer.writeheader()

            for finding in findings:
                writer.writerow(finding.to_dict())

    @staticmethod
    def write_terminal(
        findings: list[Finding],
        output: TextIO,
    ) -> None:
        """Write a compact terminal report."""

        for item in findings:
            output.write(
                f"{item.status} {item.response_size:>8} "
                f"{item.response_time:>8.3f}s {item.url}\n"
            )
