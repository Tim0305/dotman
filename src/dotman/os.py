import platform
from enum import StrEnum


class OS(StrEnum):
    WINDOWS = "windows"
    LINUX = "linux"
    MAC_OS = "mac_os"
    NONE = "none"


def get_current_OS() -> OS:
    os = platform.system()
    if os == "Windows":
        return OS.WINDOWS
    elif os == "Linux":
        return OS.LINUX
    else:
        return OS.NONE
