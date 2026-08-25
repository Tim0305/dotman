from rich.console import Console
from rich.align import Align

console = Console()


def print(text: str = "", style: str = "") -> None:
    console.print(text, style=style)


def print_center(text: str = "", style: str = "") -> None:
    console.print(Align.center(text), style=style)


def print_error(text: str = "", style: str = "") -> None:
    style += " red bold"
    print(text, style)


def print_success(text: str = "", style: str = "") -> None:
    style += " green bold"
    print(text, style)
