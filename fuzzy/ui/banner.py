"""FUZZY startup branding."""

from rich.align import Align
from rich.console import Console
from rich.panel import Panel
from rich.text import Text

LOGO = r"""
███████╗██╗   ██╗███████╗███████╗██╗   ██╗
██╔════╝██║   ██║╚══███╔╝╚══███╔╝╚██╗ ██╔╝
█████╗  ██║   ██║  ███╔╝  ███╔╝   ╚████╔╝
██╔══╝  ██║   ██║ ███╔╝  ███╔╝     ╚██╔╝
██║     ╚██████╔╝███████╗███████╗   ██║
╚═╝      ╚═════╝ ╚══════╝╚══════╝   ╚═╝

                              - BY PRUTHVI
"""


def show_banner(console: Console) -> None:
    """Display the FUZZY application banner."""

    content = Text(LOGO, style="bold bright_green")
    content.append("\nFIND WHAT OTHERS DON'T SEE", style="bold cyan")
    content.append("\nFAST. PRECISE. RELENTLESS.", style="magenta")

    content.append("\n\nDEVELOPED BY PRUTHVI", style="bold bright_green")
    content.append("\ngithub.com/PruthviGit99", style="cyan")

    console.print(
        Panel(
            Align.center(content),
            border_style="bright_green",
            padding=(1, 2),
        )
    )
