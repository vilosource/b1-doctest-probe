import pytest
import sys
sys.path.insert(0, '..')
import revwords


def test_reverse_words_basic():
    assert revwords.reverse_words("hello world") == "world hello"


def test_reverse_words_multiple():
    assert revwords.reverse_words("a b c") == "c b a"


def test_reverse_words_empty():
    assert revwords.reverse_words("") == ""


def test_reverse_words_single():
    assert revwords.reverse_words("single") == "single"


def test_reverse_words_whitespace():
    assert revwords.reverse_words("  a  b  ") == "b a"