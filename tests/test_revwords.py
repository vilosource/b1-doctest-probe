import pytest

from revwords import reverse_words


def test_reverse_words_basic():
    assert reverse_words("hello world") == "world hello"


def test_reverse_words_three():
    assert reverse_words("a b c") == "c b a"


def test_reverse_words_empty():
    assert reverse_words("") == ""


def test_reverse_words_single():
    assert reverse_words("single") == "single"


def test_reverse_words_whitespace_collapse():
    assert reverse_words("  a  b  ") == "b a"