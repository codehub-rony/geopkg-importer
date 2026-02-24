from pathlib import Path
from typing import Iterable, List

def list_geopackages(folder: Path) -> List[Path]:
    """
    Return all .gpkg files in a folder.
    """
    if not folder.exists():
        raise FileNotFoundError(f"Folder does not exist: {folder}")

    if not folder.is_dir():
        raise NotADirectoryError(f"Not a directory: {folder}")

    return sorted(folder.glob("*.gpkg"))

def remove_file(path: Path) -> None:
    """
    Remove a file if it exists.
    """
    if path.exists():
        path.unlink()