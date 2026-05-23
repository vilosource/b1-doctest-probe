def reverse_words(text: str) -> str:
    """Reverse the order of words in a string.

    Words are separated by whitespace. Consecutive whitespace is collapsed
    to a single space in the output, and there are no leading or trailing
    spaces in the result.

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
    return " ".join(text.split()[::-1])