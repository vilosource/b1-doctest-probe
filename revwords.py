def reverse_words(text: str) -> str:
    """
    Reverse the order of words in a string.

    >>> reverse_words("hello world")
    'world hello'
    >>> reverse_words("")
    ''
    """
    words = text.split()
    return " ".join(reversed(words))