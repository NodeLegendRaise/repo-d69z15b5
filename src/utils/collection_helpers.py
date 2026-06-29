"""Collection manipulation utility functions."""

from typing import Any, Callable, Dict, List, Optional, TypeVar

T = TypeVar("T")


def flatten(nested_list: List) -> List:
    """Flatten a nested list into a single-level list."""
    result = []
    for item in nested_list:
        if isinstance(item, list):
            result.extend(flatten(item))
        else:
            result.append(item)
    return result


def chunk(lst: List[T], size: int) -> List[List[T]]:
    """Split a list into chunks of the given size."""
    if size <= 0:
        raise ValueError("Chunk size must be positive")
    return [lst[i : i + size] for i in range(0, len(lst), size)]


def unique(lst: List) -> List:
    """Return unique elements from a list while preserving order."""
    seen = set()
    result = []
    for item in lst:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result


def group_by(lst: List[T], key_func: Callable[[T], Any]) -> Dict[Any, List[T]]:
    """Group elements by the result of key_func."""
    result: Dict[Any, List[T]] = {}
    for item in lst:
        key = key_func(item)
        if key not in result:
            result[key] = []
        result[key].append(item)
    return result


def find(lst: List[T], predicate: Callable[[T], bool]) -> Optional[T]:
    """Find the first element matching the predicate."""
    for item in lst:
        if predicate(item):
            return item
    return None


def partition(lst: List[T], predicate: Callable[[T], bool]) -> tuple:
    """Partition a list into two lists based on a predicate."""
    true_list: List[T] = []
    false_list: List[T] = []
    for item in lst:
        if predicate(item):
            true_list.append(item)
        else:
            false_list.append(item)
    return true_list, false_list


def deep_merge(dict1: Dict, dict2: Dict) -> Dict:
    """Deep merge two dictionaries. dict2 values override dict1."""
    result = dict1.copy()
    for key, value in dict2.items():
        if key in result and isinstance(result[key], dict) and isinstance(value, dict):
            result[key] = deep_merge(result[key], value)
        else:
            result[key] = value
    return result


def invert_dict(d: Dict) -> Dict:
    """Invert a dictionary (swap keys and values)."""
    return {v: k for k, v in d.items()}
