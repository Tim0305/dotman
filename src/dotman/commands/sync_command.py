from ..configs import *
from ..file_manager import *
from ..os import *


def sync() -> None:
    manager = ConfigManager()
    manager.sync_files()
