import pytest
from lib.palindrome import longest_palindromic_substring

def test_basic_palindromes():
    assert longest_palindromic_substring("babad") in ["bab", "aba"]
    assert longest_palindromic_substring("cbbd") == "bb"
    assert longest_palindromic_substring("racecar") == "racecar"

def test_single_character():
    assert longest_palindromic_substring("a") == "a"

def test_two_different_characters():
    assert longest_palindromic_substring("ac") in ["a", "c"]

def test_entire_string_is_palindrome():
    assert longest_palindromic_substring("noon") == "noon"
    assert longest_palindromic_substring("level") == "level"

def test_empty_string():
    assert longest_palindromic_substring("") == ""

def test_no_palindrome_longer_than_one():
    result = longest_palindromic_substring("abcde")
    assert len(result) == 1
    assert result in "abcde"

def test_long_string():
    s = "a" * 500 + "b" + "a" * 500
    assert longest_palindromic_substring(s) == s

def test_digits_and_letters():
    assert longest_palindromic_substring("123abccba321") == "123abccba321"
    assert longest_palindromic_substring("abc1221xyz") == "1221"
