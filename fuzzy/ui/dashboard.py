"""Rich-based scan summary and colored discovery results."""

from rich.console import Console
from rich.table import Table

from fuzzy.models import Finding, ScanStatistics


def status_color(status: int | None) -> str:
    """Return a color based on HTTP status category."""

    if status is None:
        return "bright_red"
    if 200 <= status < 300:
        return "bright_green"
    if 300 <= status < 400:
        return "bright_cyan"
    if 400 <= status < 500:
        return "bright_yellow"
    return "bright_red"


def show_summary(
    console: Console,
    statistics: ScanStatistics,
    findings: list[Finding],
) -> None:
    """Render the final scan summary."""

    table = Table(
        title="[bold bright_cyan]FUZZY — Discovery Summary[/bold bright_cyan]",
        border_style="bright_blue",
    )

    table.add_column("Metric", style="bright_cyan")
    table.add_column("Value", style="bold bright_green", justify="right")

    table.add_row("Completed", str(statistics.completed))
    table.add_row("Failed", str(statistics.failed))
    table.add_row("Findings", str(statistics.findings))
    table.add_row("Elapsed", f"{statistics.elapsed:.2f}s")

    rate = statistics.completed / statistics.elapsed if statistics.elapsed > 0 else 0

    table.add_row("Requests/sec", f"{rate:.2f}")

    console.print(table)

    if findings:
        results = Table(
            title="[bold bright_green]Discovery Results[/bold bright_green]",
            border_style="bright_cyan",
            show_lines=False,
        )

        results.add_column("Status", justify="center")
        results.add_column("Size", justify="right", style="bright_white")
        results.add_column("Time", justify="right", style="dim")
        results.add_column("URL", style="cyan")

        for item in findings:
            color = status_color(item.status)

            results.add_row(
                f"[bold {color}]{item.status if item.status is not None else 'ERR'}[/]",
                str(item.response_size),
                f"{item.response_time:.3f}s",
                item.url,
            )

        console.print(results)
