import json
import os
import stat
from .os import *
from .file_manager import *
from dataclasses import dataclass, field
from .constants import FILENAME


@dataclass
class Config:
    name: str
    enabled: bool = True
    paths: dict[OS, set[str]] = field(
        default_factory=lambda: {OS.WINDOWS: set(), OS.LINUX: set(), OS.MAC_OS: set()}
    )

    def __add_path(self, os: OS, path: str) -> None:
        self.paths[os].add(path)

    @classmethod
    def from_dict(cls, data: dict) -> Config:
        name = data.get("name")
        enabled = data.get("enabled")
        paths_data = data.get("paths")

        if name == None or enabled == None or paths_data == None:
            raise RuntimeError("JSON file is corrupted or the user modified it")

        config = cls(name, enabled)

        for os, paths in paths_data.items():
            for path in paths:
                config.__add_path(OS(os), path)

        return config

    def get_os_paths(self, os: OS) -> set[str]:
        return self.paths[os]

    def get_paths(self) -> set[str]:
        paths: set[str] = set()
        for os_path, p in self.paths.items():
            paths.update(p)
        return paths

    def to_string(self) -> str:
        string = "Name: " + self.name + "\n"
        string += "Enabled: " + str(self.enabled) + "\n"

        for os, paths in self.paths.items():
            string += os.value + ": " + str(paths) + "\n"

        return string

    def to_json(self) -> dict:
        return {
            "name": self.name,
            "enabled": self.enabled,
            "paths": {k.value: v for k, v in self.paths.items()},
        }


class ConfigManager:
    def __init__(self, filepath: str = FILENAME):
        self.configs: dict[str, Config] = {}
        try:
            data = []
            with open(FILENAME, "r") as f:
                data = json.load(f)

            # Parse data
            for c in data:
                config = Config.from_dict(c)
                self.configs[config.name] = c

        except FileNotFoundError:
            raise RuntimeError(
                f"File '{FILENAME}' doesn't exist in the current directory"
            )

    def get_configs(self) -> dict[str, Config]:
        return self.configs

    def get_config(self, name: str) -> Config | None:
        if name in self.configs:
            return self.configs[name]
        return None

    def write_json(self) -> None:
        # Change permissions to allow read and write access
        os.chmod(FILENAME, stat.S_IRUSR | stat.S_IWUSR)

        formatted_configs = [config.to_json() for config in self.configs.values()]
        with open(FILENAME, "w") as f:
            json.dump(formatted_configs, f, indent=2)

        # Change to read only
        os.chmod(FILENAME, stat.S_IRUSR)

    def sync_files(
        self, config: Config | None = None, prev_config: Config | None = None
    ) -> None:
        if config:
            if prev_config:
                if prev_config.enabled and not config.enabled:
                    self.remove_config_files(config)
                elif not prev_config.enabled and config.enabled:
                    self.copy_config_files(config)
            else:
                self.__sync_config(config)
        else:
            for c in self.configs.values():
                self.__sync_config(c)

    def __sync_config(self, config: Config) -> None:
        if not config.enabled:
            return

        os = get_current_OS()
        paths = config.get_os_paths(os)
        for path in paths:
            remove_files(config.name, path)
            copy_files(config.name, path)

    def copy_config_files(self, config: Config) -> None:
        os = get_current_OS()
        paths = config.get_os_paths(os)
        for path in paths:
            copy_files(config.name, path)

    def remove_config_files(self, config: Config) -> None:
        os = get_current_OS()
        paths = config.get_os_paths(os)
        for path in paths:
            remove_files(config.name, path)

    def add_config(self, config: Config) -> None:
        if config.name in self.configs:
            raise RuntimeError(f"Config with name '{config.name}' already exists")

        self.configs[config.name] = config
        create_dir(config.name)

    def update_config(self, name: str, new_config: Config) -> None:
        if name not in self.configs:
            raise RuntimeError(f"Config with name '{name}' was not found")

        if new_config.name != name:
            if new_config.name in self.configs:
                raise RuntimeError(
                    f"Config with name '{new_config.name}' already exists"
                )

            rename_dir(name, new_config.name)
            self.configs.pop(name)
            self.configs[new_config.name] = new_config
        else:
            self.configs[name] = new_config

        self.sync_files()

    def remove_config(self, name: str) -> None:
        if name not in self.configs:
            raise RuntimeError(f"Config with name '{name}' was not found")

        self.configs.pop(name)
        remove_dir(name)
