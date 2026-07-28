import shutil
import filecmp
import json
from pathlib import Path
from .constants import FILENAME


def validate_src(src: Path) -> None:
    if not src.exists() or src.exists() and not src.is_dir():
        raise RuntimeError(f"Source: '{str(src.resolve())}' must exist and be a folder")


def validate_dst(dst: Path) -> None:
    if dst.exists() and not dst.is_dir():
        raise RuntimeError(f"Destinatary: '{str(dst.resolve())}' must be a folder")


def create_json() -> None:
    file = Path(FILENAME)
    if not (file.exists() and file.is_file()):
        with open(FILENAME, "w") as f:
            json.dump([], f)  # Write an empty array


def create_dir(name: str) -> None:
    path = Path(name)
    # Create folder
    path.mkdir()


def rename_dir(name: str, new_name: str) -> None:
    path = Path(name)
    # Rename
    path.rename(new_name)


def remove_dir(name: str) -> None:
    shutil.rmtree(name)


def copy_files(src_path: str, dst_path: str) -> None:
    src = Path(src_path)
    dst = Path(dst_path)

    validate_src(src)
    validate_dst(dst)

    shutil.copytree(src_path, dst_path, dirs_exist_ok=True)


def remove_files(src_path: str, dst_path: str) -> None:
    src = Path(src_path)
    dst = Path(dst_path)

    validate_src(src)
    validate_dst(dst)

    src_files = [item for item in src.rglob("*") if item.is_file()]
    src_files = sorted(src_files, key=lambda file: len(file.parts), reverse=True)

    for item in src_files:
        if item.is_file():
            relative_path = item.relative_to(src_path)
            dst_file = dst / relative_path

            if dst_file.is_file():
                is_equal = filecmp.cmp(item, dst_file, shallow=False)
                if is_equal:
                    parent = dst_file.parent
                    dst_file.unlink()
                    total_parent_files = sum(
                        1 for file in parent.glob("*") if file.is_file()
                    )
                    if total_parent_files == 0:
                        parent.rmdir()
