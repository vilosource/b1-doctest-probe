def reverse_words(text: str) -> str:
    """Reverse the order of words in a string.

    Words are separated by whitespace. Consecutive whitespace is collapsed
    to a single space in the output, with no leading or trailing spaces.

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