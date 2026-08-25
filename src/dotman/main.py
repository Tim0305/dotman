import typer
from .commands import *

# CLI
app = typer.Typer()

# Commands
app.add_typer(version_app)

if __name__ == "__main__":
    app()
