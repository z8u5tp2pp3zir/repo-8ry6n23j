"""Comprehensive tests for string_utils module."""

from src.string_utils import (
    reverse_string,
    capitalize_words,
    truncate,
    count_vowels,
    is_palindrome,
    snake_to_camel,
    camel_to_snake,
)


class TestReverseString:
    def test_basic(self):
        assert reverse_string("hello") == "olleh"

    def test_empty(self):
        assert reverse_string("") == ""

    def test_single_char(self):
        assert reverse_string("a") == "a"

    def test_palindrome(self):
        assert reverse_string("racecar") == "racecar"


class TestCapitalizeWords:
    def test_basic(self):
        assert capitalize_words("hello world") == "Hello World"

    def test_single_word(self):
        assert capitalize_words("python") == "Python"

    def test_already_capitalized(self):
        assert capitalize_words("Hello World") == "Hello World"

    def test_all_lowercase(self):
        assert capitalize_words("a b c") == "A B C"


class TestTruncate:
    def test_no_truncation_needed(self):
        assert truncate("hello", 10) == "hello"

    def test_exact_length(self):
        assert truncate("hello", 5) == "hello"

    def test_truncation(self):
        assert truncate("hello world", 8) == "hello..."

    def test_custom_suffix(self):
        assert truncate("hello world", 9, suffix="~") == "hello wo~"


class TestCountVowels:
    def test_basic(self):
        assert count_vowels("hello") == 2

    def test_no_vowels(self):
        assert count_vowels("rhythm") == 0

    def test_all_vowels(self):
        assert count_vowels("aeiou") == 5

    def test_case_insensitive(self):
        assert count_vowels("AEIOU") == 5

    def test_empty_string(self):
        assert count_vowels("") == 0


class TestIsPalindrome:
    def test_palindrome(self):
        assert is_palindrome("racecar") is True

    def test_not_palindrome(self):
        assert is_palindrome("hello") is False

    def test_case_insensitive(self):
        assert is_palindrome("Racecar") is True

    def test_with_spaces(self):
        assert is_palindrome("nurses run") is True

    def test_empty_string(self):
        assert is_palindrome("") is True


class TestSnakeToCamel:
    def test_basic(self):
        assert snake_to_camel("hello_world") == "helloWorld"

    def test_multiple_words(self):
        assert snake_to_camel("my_variable_name") == "myVariableName"

    def test_single_word(self):
        assert snake_to_camel("hello") == "hello"


class TestCamelToSnake:
    def test_basic(self):
        assert camel_to_snake("helloWorld") == "hello_world"

    def test_multiple_words(self):
        assert camel_to_snake("myVariableName") == "my_variable_name"

    def test_single_word(self):
        assert camel_to_snake("hello") == "hello"

    def test_starts_lowercase(self):
        assert camel_to_snake("getHTTPResponse") == "get_h_t_t_p_response"
