"""Comprehensive tests for validation module."""

import pytest

from src.validation import (
    is_valid_email,
    is_valid_url,
    is_valid_ip,
    is_valid_phone,
    is_strong_password,
    is_valid_date,
    sanitize_input,
)


class TestIsValidEmail:
    def test_valid_emails(self):
        assert is_valid_email("user@example.com") is True
        assert is_valid_email("user.name@domain.org") is True
        assert is_valid_email("user+tag@sub.domain.co") is True
        assert is_valid_email("name123@test.io") is True

    def test_invalid_emails(self):
        assert is_valid_email("") is False
        assert is_valid_email("user") is False
        assert is_valid_email("user@") is False
        assert is_valid_email("@domain.com") is False
        assert is_valid_email("user@.com") is False
        assert is_valid_email("user@domain") is False


class TestIsValidUrl:
    def test_valid_urls(self):
        assert is_valid_url("http://example.com") is True
        assert is_valid_url("https://www.example.com") is True
        assert is_valid_url("https://example.com/path?q=1") is True
        assert is_valid_url("http://sub.domain.com/page") is True

    def test_invalid_urls(self):
        assert is_valid_url("") is False
        assert is_valid_url("example.com") is False
        assert is_valid_url("ftp://example.com") is False
        assert is_valid_url("http://") is False


class TestIsValidIp:
    def test_valid_ips(self):
        assert is_valid_ip("192.168.1.1") is True
        assert is_valid_ip("0.0.0.0") is True
        assert is_valid_ip("255.255.255.255") is True
        assert is_valid_ip("10.0.0.1") is True

    def test_invalid_ips(self):
        assert is_valid_ip("") is False
        assert is_valid_ip("256.1.1.1") is False
        assert is_valid_ip("1.2.3") is False
        assert is_valid_ip("1.2.3.4.5") is False
        assert is_valid_ip("01.02.03.04") is False
        assert is_valid_ip("a.b.c.d") is False
        assert is_valid_ip("-1.0.0.0") is False


class TestIsValidPhone:
    def test_valid_phones(self):
        assert is_valid_phone("5551234567") is True
        assert is_valid_phone("(555) 123-4567") is True
        assert is_valid_phone("555-123-4567") is True
        assert is_valid_phone("+1 555 123 4567") is True
        assert is_valid_phone("15551234567") is True

    def test_invalid_phones(self):
        assert is_valid_phone("") is False
        assert is_valid_phone("123") is False
        assert is_valid_phone("abcdefghij") is False
        assert is_valid_phone("12345678901234") is False


class TestIsStrongPassword:
    def test_strong_passwords(self):
        assert is_strong_password("Str0ng!Pass") is True
        assert is_strong_password("C0mpl3x@pwd") is True
        assert is_strong_password("MyP@ss1234") is True

    def test_weak_passwords(self):
        assert is_strong_password("short1!") is False  # too short
        assert is_strong_password("nouppercase1!") is False  # no uppercase
        assert is_strong_password("NOLOWERCASE1!") is False  # no lowercase
        assert is_strong_password("NoDigits!!") is False  # no digit
        assert is_strong_password("NoSpecial1") is False  # no special char


class TestIsValidDate:
    def test_valid_yyyy_mm_dd(self):
        assert is_valid_date("2024-01-15") is True
        assert is_valid_date("2000-12-31") is True

    def test_invalid_yyyy_mm_dd(self):
        assert is_valid_date("2024-13-01") is False  # invalid month
        assert is_valid_date("2024-00-01") is False  # zero month
        assert is_valid_date("2024-01-32") is False  # invalid day
        assert is_valid_date("24-01-15") is False  # wrong format

    def test_valid_mm_dd_yyyy(self):
        assert is_valid_date("01/15/2024", fmt="MM/DD/YYYY") is True
        assert is_valid_date("12/31/2000", fmt="MM/DD/YYYY") is True

    def test_invalid_mm_dd_yyyy(self):
        assert is_valid_date("13/01/2024", fmt="MM/DD/YYYY") is False
        assert is_valid_date("01/32/2024", fmt="MM/DD/YYYY") is False

    def test_valid_dd_mm_yyyy(self):
        assert is_valid_date("15-01-2024", fmt="DD-MM-YYYY") is True
        assert is_valid_date("31-12-2000", fmt="DD-MM-YYYY") is True

    def test_invalid_dd_mm_yyyy(self):
        assert is_valid_date("32-01-2024", fmt="DD-MM-YYYY") is False
        assert is_valid_date("15-13-2024", fmt="DD-MM-YYYY") is False

    def test_unsupported_format_raises(self):
        with pytest.raises(ValueError, match="Unsupported date format"):
            is_valid_date("2024-01-15", fmt="YYYY/MM/DD")


class TestSanitizeInput:
    def test_strips_html(self):
        assert sanitize_input("<b>hello</b>") == "hello"
        assert sanitize_input("<script>alert('x')</script>") == "alert('x')"

    def test_trims_whitespace(self):
        assert sanitize_input("  hello  ") == "hello"
        assert sanitize_input("\n\ttab\t\n") == "tab"

    def test_converts_non_strings(self):
        assert sanitize_input(123) == "123"
        assert sanitize_input(None) == "None"

    def test_complex_html(self):
        assert sanitize_input('<a href="http://x.com">link</a>') == "link"
