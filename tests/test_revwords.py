import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import revwords


def test_reverse_basic():
    assert revwords.reverse_words("hello world") == "world hello"


def test_reverse_multiple_words():
    assert revwords.reverse_words("a b c") == "c b a"


def test_reverse_empty_string():
    assert revwords.reverse_words("") == ""


def test_reverse_single_word():
    assert revwords.reverse_words("single") == "single"


def test_reverse_whitespace_collapse():
    assert revwords.reverse_words("  a  b  ") == "b a"