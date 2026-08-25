from pathlib import Path
import tomllib


def get_version():
    path = Path("pyproject.toml")

    with open(path, "rb") as f:
        data = tomllib.load(f)

    if "project" in data and "version" in data["project"]:
        return data["project"]["version"]


FILENAME = "dotman.json"
BANNER = r"""
 ____      _                 
|    \ ___| |_ _____ ___ ___ 
|  |  | . |  _|     | .'|   |
|____/|___|_| |_|_|_|__,|_|_|
"""

VERSION = str(get_version())
