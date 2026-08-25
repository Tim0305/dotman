import typer
from ..console import *
from ..constants import BANNER, VERSION

version_app = typer.Typer()


@version_app.command()
def version() -> None:
    print(BANNER)
    print()
    print("Version " + VERSION)
    print()
