"""File system utility functions."""

import os
import json
from pathlib import Path
from typing import Any, Dict, List, Optional


def read_text_file(path: str) -> str:
    """Read and return the contents of a text file."""
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def write_text_file(path: str, content: str) -> None:
    """Write content to a text file."""
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)


def read_json_file(path: str) -> Any:
    """Read and parse a JSON file."""
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def write_json_file(path: str, data: Any, indent: int = 2) -> None:
    """Write data to a JSON file."""
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=indent)


def ensure_directory(path: str) -> None:
    """Create a directory and any necessary parents."""
    os.makedirs(path, exist_ok=True)


def list_files(
    directory: str,
    extension: Optional[str] = None,
    recursive: bool = False,
) -> List[str]:
    """List files in a directory, optionally filtered by extension."""
    dir_path = Path(directory)
    if not dir_path.is_dir():
        raise FileNotFoundError(f"Directory not found: {directory}")

    if recursive:
        pattern = f"**/*{extension}" if extension else "**/*"
        return [str(p) for p in dir_path.glob(pattern) if p.is_file()]
    else:
        pattern = f"*{extension}" if extension else "*"
        return [str(p) for p in dir_path.glob(pattern) if p.is_file()]


def get_file_size(path: str) -> int:
    """Get the size of a file in bytes."""
    return os.path.getsize(path)


def file_exists(path: str) -> bool:
    """Check if a file exists."""
    return os.path.isfile(path)


def get_file_extension(path: str) -> str:
    """Get the file extension (including the dot)."""
    return os.path.splitext(path)[1]


def merge_json_files(paths: List[str]) -> Dict[str, Any]:
    """Merge multiple JSON files (must be dicts) into a single dict."""
    result: Dict[str, Any] = {}
    for path in paths:
        data = read_json_file(path)
        if not isinstance(data, dict):
            raise TypeError(f"Expected dict in {path}, got {type(data).__name__}")
        result.update(data)
    return result
