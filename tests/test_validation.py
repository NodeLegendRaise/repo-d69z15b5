"""Tests for validation module."""

import pytest

from src.utils.validation import (
    is_strong_password,
    is_valid_email,
    is_valid_ip,
    is_valid_phone,
    is_valid_url,
    sanitize_input,
    validate_range,
)


class TestIsValidEmail:
    def test_valid(self):
        assert is_valid_email("user@example.com") is True

    def test_valid_with_dots(self):
        assert is_valid_email("first.last@example.co.uk") is True

    def test_valid_with_plus(self):
        assert is_valid_email("user+tag@example.com") is True

    def test_invalid_no_at(self):
        assert is_valid_email("userexample.com") is False

    def test_invalid_no_domain(self):
        assert is_valid_email("user@") is False

    def test_invalid_no_tld(self):
        assert is_valid_email("user@example") is False

    def test_empty(self):
        assert is_valid_email("") is False

    def test_type_error(self):
        with pytest.raises(TypeError):
            is_valid_email(123)


class TestIsValidUrl:
    def test_valid_http(self):
        assert is_valid_url("http://example.com") is True

    def test_valid_https(self):
        assert is_valid_url("https://example.com") is True

    def test_valid_with_path(self):
        assert is_valid_url("https://example.com/path/to/page") is True

    def test_invalid_no_protocol(self):
        assert is_valid_url("example.com") is False

    def test_invalid_ftp(self):
        assert is_valid_url("ftp://example.com") is False

    def test_empty(self):
        assert is_valid_url("") is False

    def test_type_error(self):
        with pytest.raises(TypeError):
            is_valid_url(None)


class TestIsValidIp:
    def test_valid(self):
        assert is_valid_ip("192.168.1.1") is True

    def test_valid_zeros(self):
        assert is_valid_ip("0.0.0.0") is True

    def test_valid_max(self):
        assert is_valid_ip("255.255.255.255") is True

    def test_invalid_out_of_range(self):
        assert is_valid_ip("256.1.1.1") is False

    def test_invalid_too_few_octets(self):
        assert is_valid_ip("192.168.1") is False

    def test_invalid_leading_zeros(self):
        assert is_valid_ip("192.168.01.1") is False

    def test_invalid_non_numeric(self):
        assert is_valid_ip("192.168.a.1") is False

    def test_invalid_negative(self):
        assert is_valid_ip("192.168.-1.1") is False

    def test_empty(self):
        assert is_valid_ip("") is False

    def test_type_error(self):
        with pytest.raises(TypeError):
            is_valid_ip(12345)


class TestIsValidPhone:
    def test_valid_10_digits(self):
        assert is_valid_phone("5551234567") is True

    def test_valid_with_dashes(self):
        assert is_valid_phone("555-123-4567") is True

    def test_valid_with_parens(self):
        assert is_valid_phone("(555) 123-4567") is True

    def test_valid_with_country_code(self):
        assert is_valid_phone("+1 555 123 4567") is True

    def test_valid_with_leading_1(self):
        assert is_valid_phone("15551234567") is True

    def test_invalid_too_short(self):
        assert is_valid_phone("12345") is False

    def test_invalid_too_long(self):
        assert is_valid_phone("123456789012345") is False

    def test_type_error(self):
        with pytest.raises(TypeError):
            is_valid_phone(5551234567)


class TestIsStrongPassword:
    def test_strong(self):
        assert is_strong_password("Str0ng!Pass") is True

    def test_no_upper(self):
        assert is_strong_password("weak1!pass") is False

    def test_no_lower(self):
        assert is_strong_password("WEAK1!PASS") is False

    def test_no_digit(self):
        assert is_strong_password("Weak!Pass") is False

    def test_no_special(self):
        assert is_strong_password("Weak1Pass") is False

    def test_too_short(self):
        assert is_strong_password("S1!a") is False

    def test_custom_min_length(self):
        assert is_strong_password("S1!abcde", min_length=10) is False

    def test_type_error(self):
        with pytest.raises(TypeError):
            is_strong_password(12345)


class TestSanitizeInput:
    def test_removes_angle_brackets(self):
        assert sanitize_input("<script>alert('xss')</script>") == "scriptalert(xss)script"

    def test_removes_quotes(self):
        assert sanitize_input('say "hello"') == "say hello"

    def test_strips_whitespace(self):
        assert sanitize_input("  hello  ") == "hello"

    def test_removes_ampersand(self):
        assert sanitize_input("a & b") == "a  b"

    def test_clean_input(self):
        assert sanitize_input("hello world") == "hello world"

    def test_type_error(self):
        with pytest.raises(TypeError):
            sanitize_input(123)


class TestValidateRange:
    def test_within_range(self):
        assert validate_range(5, 1, 10) is True

    def test_at_min(self):
        assert validate_range(1, 1, 10) is True

    def test_at_max(self):
        assert validate_range(10, 1, 10) is True

    def test_below_min(self):
        assert validate_range(0, 1, 10) is False

    def test_above_max(self):
        assert validate_range(11, 1, 10) is False

    def test_no_min(self):
        assert validate_range(5, max_val=10) is True

    def test_no_max(self):
        assert validate_range(5, min_val=1) is True

    def test_no_bounds(self):
        assert validate_range(999) is True

    def test_invalid_type(self):
        assert validate_range("abc") is False

    def test_string_number(self):
        assert validate_range("5", 1, 10) is True
