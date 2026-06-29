"""File system utility functions."""

import json
import os
from pathlib import Path
from typing import Any, Dict, List, Optional


def get_file_extension(filepath: str) -> str:
    """Get the file extension from a filepath."""
    if not isinstance(filepath, str):
        raise TypeError("Input must be a string")
    return Path(filepath).suffix


def get_file_name(filepath: str, with_extension: bool = True) -> str:
    """Get the file name from a filepath."""
    if not isinstance(filepath, str):
        raise TypeError("Input must be a string")
    if with_extension:
        return Path(filepath).name
    return Path(filepath).stem


def ensure_directory(path: str) -> bool:
    """Ensure a directory exists, creating it if necessary."""
    if not isinstance(path, str):
        raise TypeError("Input must be a string")
    try:
        os.makedirs(path, exist_ok=True)
        return True
    except OSError:
        return False


def read_json(filepath: str) -> Optional[Dict[str, Any]]:
    """Read and parse a JSON file."""
    if not isinstance(filepath, str):
        raise TypeError("Input must be a string")
    try:
        with open(filepath, "r") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError, OSError):
        return None


def write_json(filepath: str, data: Any, indent: int = 2) -> bool:
    """Write data to a JSON file."""
    if not isinstance(filepath, str):
        raise TypeError("filepath must be a string")
    try:
        with open(filepath, "w") as f:
            json.dump(data, f, indent=indent)
        return True
    except (OSError, TypeError):
        return False


def list_files(
    directory: str, extension: Optional[str] = None, recursive: bool = False
) -> List[str]:
    """List files in a directory, optionally filtering by extension."""
    if not isinstance(directory, str):
        raise TypeError("Input must be a string")
    if not os.path.isdir(directory):
        return []
    files = []
    if recursive:
        for root, _, filenames in os.walk(directory):
            for filename in filenames:
                if extension is None or filename.endswith(extension):
                    files.append(os.path.join(root, filename))
    else:
        for filename in os.listdir(directory):
            full_path = os.path.join(directory, filename)
            if os.path.isfile(full_path):
                if extension is None or filename.endswith(extension):
                    files.append(full_path)
    return sorted(files)


def get_file_size(filepath: str) -> Optional[int]:
    """Get the size of a file in bytes."""
    if not isinstance(filepath, str):
        raise TypeError("Input must be a string")
    try:
        return os.path.getsize(filepath)
    except OSError:
        return None


def human_readable_size(size_bytes: int) -> str:
    """Convert bytes to a human-readable string."""
    if not isinstance(size_bytes, int):
        raise TypeError("Input must be an integer")
    if size_bytes < 0:
        raise ValueError("Size must be non-negative")
    if size_bytes == 0:
        return "0 B"
    units = ["B", "KB", "MB", "GB", "TB"]
    unit_index = 0
    size = float(size_bytes)
    while size >= 1024 and unit_index < len(units) - 1:
        size /= 1024
        unit_index += 1
    if size == int(size):
        return f"{int(size)} {units[unit_index]}"
    return f"{size:.1f} {units[unit_index]}"
