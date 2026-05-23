def reverse_words(text: str) -> str:
    """
    Reverse the order of words in a string.

    Consecutive whitespace in the input is collapsed to single spaces
    in the output, and leading/trailing whitespace is removed.

    >>> reverse_words("hello world")
    'world hello'
    >>> reverse_words("a b c")
    'c b a'
    >>> reverse_words("")
    ''
    >>> reverse_words("single")
    'single'
    >>> reverse_words("  a  b  ")
    'b a'
    """
    words = text.split()
    return " ".join(reversed(words))