"""Tests for date_helpers module."""

from datetime import datetime, timedelta

import pytest

from src.utils.date_helpers import (
    add_days,
    days_between,
    end_of_day,
    format_date,
    get_quarter,
    is_future,
    is_leap_year,
    is_weekend,
    parse_date,
    start_of_day,
    time_ago,
)


class TestParseDate:
    def test_valid_default_format(self):
        result = parse_date("2024-01-15")
        assert result == datetime(2024, 1, 15)

    def test_valid_custom_format(self):
        result = parse_date("15/01/2024", "%d/%m/%Y")
        assert result == datetime(2024, 1, 15)

    def test_invalid_date(self):
        assert parse_date("not-a-date") is None

    def test_wrong_format(self):
        assert parse_date("2024-01-15", "%d/%m/%Y") is None

    def test_type_error(self):
        with pytest.raises(TypeError):
            parse_date(12345)


class TestFormatDate:
    def test_default_format(self):
        dt = datetime(2024, 1, 15)
        assert format_date(dt) == "2024-01-15"

    def test_custom_format(self):
        dt = datetime(2024, 1, 15, 10, 30)
        assert format_date(dt, "%d/%m/%Y %H:%M") == "15/01/2024 10:30"

    def test_type_error(self):
        with pytest.raises(TypeError):
            format_date("2024-01-15")


class TestDaysBetween:
    def test_same_day(self):
        dt = datetime(2024, 1, 15)
        assert days_between(dt, dt) == 0

    def test_positive(self):
        d1 = datetime(2024, 1, 1)
        d2 = datetime(2024, 1, 31)
        assert days_between(d1, d2) == 30

    def test_reversed_order(self):
        d1 = datetime(2024, 1, 31)
        d2 = datetime(2024, 1, 1)
        assert days_between(d1, d2) == 30

    def test_type_error(self):
        with pytest.raises(TypeError):
            days_between("2024-01-01", datetime(2024, 1, 15))


class TestAddDays:
    def test_add_positive(self):
        dt = datetime(2024, 1, 1)
        result = add_days(dt, 5)
        assert result == datetime(2024, 1, 6)

    def test_add_negative(self):
        dt = datetime(2024, 1, 10)
        result = add_days(dt, -5)
        assert result == datetime(2024, 1, 5)

    def test_add_zero(self):
        dt = datetime(2024, 1, 15)
        assert add_days(dt, 0) == dt

    def test_type_error_datetime(self):
        with pytest.raises(TypeError):
            add_days("2024-01-01", 5)

    def test_type_error_days(self):
        with pytest.raises(TypeError):
            add_days(datetime(2024, 1, 1), 5.5)


class TestIsWeekend:
    def test_saturday(self):
        dt = datetime(2024, 1, 13)  # Saturday
        assert is_weekend(dt) is True

    def test_sunday(self):
        dt = datetime(2024, 1, 14)  # Sunday
        assert is_weekend(dt) is True

    def test_weekday(self):
        dt = datetime(2024, 1, 15)  # Monday
        assert is_weekend(dt) is False

    def test_type_error(self):
        with pytest.raises(TypeError):
            is_weekend("2024-01-13")


class TestIsLeapYear:
    def test_leap_year_divisible_by_4(self):
        assert is_leap_year(2024) is True

    def test_not_leap_year_divisible_by_100(self):
        assert is_leap_year(1900) is False

    def test_leap_year_divisible_by_400(self):
        assert is_leap_year(2000) is True

    def test_not_leap_year(self):
        assert is_leap_year(2023) is False

    def test_type_error(self):
        with pytest.raises(TypeError):
            is_leap_year("2024")


class TestGetQuarter:
    def test_q1(self):
        assert get_quarter(datetime(2024, 1, 15)) == 1
        assert get_quarter(datetime(2024, 3, 31)) == 1

    def test_q2(self):
        assert get_quarter(datetime(2024, 4, 1)) == 2
        assert get_quarter(datetime(2024, 6, 30)) == 2

    def test_q3(self):
        assert get_quarter(datetime(2024, 7, 1)) == 3
        assert get_quarter(datetime(2024, 9, 30)) == 3

    def test_q4(self):
        assert get_quarter(datetime(2024, 10, 1)) == 4
        assert get_quarter(datetime(2024, 12, 31)) == 4

    def test_type_error(self):
        with pytest.raises(TypeError):
            get_quarter("2024-01-15")


class TestStartOfDay:
    def test_basic(self):
        dt = datetime(2024, 1, 15, 14, 30, 45, 123456)
        result = start_of_day(dt)
        assert result == datetime(2024, 1, 15, 0, 0, 0, 0)

    def test_already_midnight(self):
        dt = datetime(2024, 1, 15, 0, 0, 0, 0)
        assert start_of_day(dt) == dt

    def test_type_error(self):
        with pytest.raises(TypeError):
            start_of_day("2024-01-15")


class TestEndOfDay:
    def test_basic(self):
        dt = datetime(2024, 1, 15, 14, 30)
        result = end_of_day(dt)
        assert result == datetime(2024, 1, 15, 23, 59, 59, 999999)

    def test_type_error(self):
        with pytest.raises(TypeError):
            end_of_day("2024-01-15")


class TestIsFuture:
    def test_future_date(self):
        dt = datetime.now() + timedelta(days=1)
        assert is_future(dt) is True

    def test_past_date(self):
        dt = datetime.now() - timedelta(days=1)
        assert is_future(dt) is False

    def test_type_error(self):
        with pytest.raises(TypeError):
            is_future("2099-01-01")


class TestTimeAgo:
    def test_seconds(self):
        dt = datetime.now() - timedelta(seconds=30)
        result = time_ago(dt)
        assert "seconds ago" in result

    def test_minutes(self):
        dt = datetime.now() - timedelta(minutes=5)
        result = time_ago(dt)
        assert "minutes ago" in result

    def test_hours(self):
        dt = datetime.now() - timedelta(hours=3)
        result = time_ago(dt)
        assert "hours ago" in result

    def test_days(self):
        dt = datetime.now() - timedelta(days=5)
        result = time_ago(dt)
        assert "days ago" in result

    def test_months(self):
        dt = datetime.now() - timedelta(days=60)
        result = time_ago(dt)
        assert "months ago" in result

    def test_years(self):
        dt = datetime.now() - timedelta(days=400)
        result = time_ago(dt)
        assert "years ago" in result

    def test_future(self):
        dt = datetime.now() + timedelta(days=1)
        assert time_ago(dt) == "in the future"

    def test_type_error(self):
        with pytest.raises(TypeError):
            time_ago("2024-01-01")
