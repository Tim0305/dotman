from ..configs import *
from ..file_manager import *
import copy


def disable(config_name: str) -> None:
    manager = ConfigManager()
    config = manager.get_config(config_name)
    prev_config = copy.deepcopy(config)

    if not config:
        raise RuntimeError(f"Config with name '{config_name}' was not found")

    if config.enabled:
        config.enabled = False
        manager.sync_files(config, prev_config)
        manager.write_json()
