import pytest
from text_tools import shortened, count_vowels, is_palindrome
def test_shorten_lowercase():
 assert shortened("twitter") == "twttr"
def test_shorten_uppercase_and_mixed():
 assert shortened("TWITTER") == "TWTTR"
 assert shortened("Twitter") == "Twttr"
def test_shorten_numbers_and_punctuation_kept():
 assert shortened("eCS50") == "CS50"
 assert shortened("What's your name?") == "Wht's yr nm?"
def test_shorten_empty_and_no_vowels():
 assert shortened("") == ""
 assert shortened("rhythm") == "rhythm"
def test_shorten_wrong_type():
 with pytest.raises(TypeError):
    shortened(123)
@pytest.mark.parametrize("text, expected", [
 ("", 0), ("sky", 0), ("Education", 5), ("AEIOU", 5), ("hello world", 3),
])
def test_count_vowels(text, expected):
 assert count_vowels(text) == expected
@pytest.mark.parametrize("text", ["level", "Racecar", "A man, a plan, a canal: Panama", "", "a"])

def test_is_palindrome_true(text):
 assert is_palindrome(text)
@pytest.mark.parametrize("text", ["python", "hello", "ab"])
def test_is_palindrome_false(text):
 assert not is_palindrome(text)
 