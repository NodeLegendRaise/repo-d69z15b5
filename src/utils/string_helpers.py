"""String manipulation utility functions."""


def reverse_string(s: str) -> str:
    """Reverse a string."""
    if not isinstance(s, str):
        raise TypeError("Input must be a string")
    return s[::-1]


def capitalize_words(s: str) -> str:
    """Capitalize the first letter of each word."""
    if not isinstance(s, str):
        raise TypeError("Input must be a string")
    return " ".join(word.capitalize() for word in s.split())


def truncate(s: str, max_length: int, suffix: str = "...") -> str:
    """Truncate a string to max_length, appending suffix if truncated."""
    if not isinstance(s, str):
        raise TypeError("Input must be a string")
    if max_length < 0:
        raise ValueError("max_length must be non-negative")
    if len(s) <= max_length:
        return s
    if max_length <= len(suffix):
        return s[:max_length]
    return s[: max_length - len(suffix)] + suffix


def is_palindrome(s: str) -> bool:
    """Check if a string is a palindrome (case-insensitive, ignoring spaces)."""
    if not isinstance(s, str):
        raise TypeError("Input must be a string")
    cleaned = "".join(c.lower() for c in s if c.isalnum())
    return cleaned == cleaned[::-1]


def count_vowels(s: str) -> int:
    """Count the number of vowels in a string."""
    if not isinstance(s, str):
        raise TypeError("Input must be a string")
    return sum(1 for c in s.lower() if c in "aeiou")


def snake_to_camel(s: str) -> str:
    """Convert a snake_case string to camelCase."""
    if not isinstance(s, str):
        raise TypeError("Input must be a string")
    components = s.split("_")
    if not components:
        return ""
    return components[0] + "".join(x.title() for x in components[1:])


def camel_to_snake(s: str) -> str:
    """Convert a camelCase string to snake_case."""
    if not isinstance(s, str):
        raise TypeError("Input must be a string")
    result = []
    for i, c in enumerate(s):
        if c.isupper() and i > 0:
            result.append("_")
        result.append(c.lower())
    return "".join(result)
