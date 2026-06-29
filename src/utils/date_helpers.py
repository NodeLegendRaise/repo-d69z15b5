"""Date and time utility functions."""

from datetime import datetime, timedelta
from typing import Optional


def parse_date(date_str: str, fmt: str = "%Y-%m-%d") -> Optional[datetime]:
    """Parse a date string into a datetime object."""
    if not isinstance(date_str, str):
        raise TypeError("date_str must be a string")
    try:
        return datetime.strptime(date_str, fmt)
    except ValueError:
        return None


def format_date(dt: datetime, fmt: str = "%Y-%m-%d") -> str:
    """Format a datetime object into a string."""
    if not isinstance(dt, datetime):
        raise TypeError("Input must be a datetime object")
    return dt.strftime(fmt)


def days_between(date1: datetime, date2: datetime) -> int:
    """Calculate the number of days between two dates."""
    if not isinstance(date1, datetime) or not isinstance(date2, datetime):
        raise TypeError("Inputs must be datetime objects")
    return abs((date2 - date1).days)


def add_days(dt: datetime, days: int) -> datetime:
    """Add a number of days to a datetime."""
    if not isinstance(dt, datetime):
        raise TypeError("Input must be a datetime object")
    if not isinstance(days, int):
        raise TypeError("days must be an integer")
    return dt + timedelta(days=days)


def is_weekend(dt: datetime) -> bool:
    """Check if a datetime falls on a weekend."""
    if not isinstance(dt, datetime):
        raise TypeError("Input must be a datetime object")
    return dt.weekday() >= 5


def is_leap_year(year: int) -> bool:
    """Check if a year is a leap year."""
    if not isinstance(year, int):
        raise TypeError("Input must be an integer")
    return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)


def get_quarter(dt: datetime) -> int:
    """Get the quarter (1-4) for a given date."""
    if not isinstance(dt, datetime):
        raise TypeError("Input must be a datetime object")
    return (dt.month - 1) // 3 + 1


def start_of_day(dt: datetime) -> datetime:
    """Return the start of the day (midnight) for a given datetime."""
    if not isinstance(dt, datetime):
        raise TypeError("Input must be a datetime object")
    return dt.replace(hour=0, minute=0, second=0, microsecond=0)


def end_of_day(dt: datetime) -> datetime:
    """Return the end of the day (23:59:59.999999) for a given datetime."""
    if not isinstance(dt, datetime):
        raise TypeError("Input must be a datetime object")
    return dt.replace(hour=23, minute=59, second=59, microsecond=999999)


def is_future(dt: datetime) -> bool:
    """Check if a datetime is in the future."""
    if not isinstance(dt, datetime):
        raise TypeError("Input must be a datetime object")
    return dt > datetime.now()


def time_ago(dt: datetime) -> str:
    """Return a human-readable 'time ago' string."""
    if not isinstance(dt, datetime):
        raise TypeError("Input must be a datetime object")
    now = datetime.now()
    diff = now - dt
    seconds = int(diff.total_seconds())
    if seconds < 0:
        return "in the future"
    if seconds < 60:
        return f"{seconds} seconds ago"
    minutes = seconds // 60
    if minutes < 60:
        return f"{minutes} minutes ago"
    hours = minutes // 60
    if hours < 24:
        return f"{hours} hours ago"
    days = hours // 24
    if days < 30:
        return f"{days} days ago"
    months = days // 30
    if months < 12:
        return f"{months} months ago"
    years = months // 12
    return f"{years} years ago"
