import re
from collections import Counter

WORD = re.compile(r"[^\W\d_]+(?:'[^\W\d_]+)*")

def tokenise(text: str) -> list[str]:
    # first step, let's just tokenise by lowercasing and splitting on whitespace. We'll improve it later.
    text = text.lower().replace("’", "'")
    return WORD.findall(text)

def word_frequencies(tokens: list[str], top: int | None = None) -> list[tuple[str, int]]:
    return sorted(Counter(tokens).most_common(top), key=lambda x: (-x[1], x[0]))

def ngrams(tokens: list[str], n: int) -> list[tuple[str, ...]]:
    """Return every run of n consecutive tokens."""
    # Fails when n < 1
    if n < 1:
        raise ValueError("n must be a positive integer")
    return [tuple(tokens[i:i+n]) for i in range(len(tokens)-n+1)]


def ngram_frequencies(tokens: list[str], n: int, top: int | None = None) -> list[tuple[tuple[str, ...], int]]:
    """Return the most common n-grams with their counts.
    function takes three inputs:
    tokens is a list of strings, such as ["the", "cat", "sat"].
    n: int is a whole number saying how many words go in each n-gram: 2 for bigrams, 3 for trigrams, and so on.
    top: int, optional number: how many of the most common n-grams to return

  The return type

    list[tuple[tuple[str, ...], int]], read from the outside in:

    list[...]: the function returns a list.
    tuple[..., int]: each item is a pair. The second element is an int, the count.
    tuple[str, ...]: the first element is itself a tuple of strings, the n-gram, exactly the type ngrams returns items as.

    So the result looks like this:

    tokens = ["the", "cat", "the", "cat", "the", "dog"], n = 2

    Returns
    (("cat", "the"), 2), (("the", "cat"), 2), (("the", "dog"), 1),
    """
    grams = ngrams(tokens, n)
    return sorted(Counter(grams).items(), key=lambda x: (-x[1], x[0]))[:top]

def type_token_ratio(tokens: list[str]) -> float:
    """Unique tokens (types) divided by total tokens.
    (tokens: list[str]) is the parameter list. This function takes one input:

    tokens is the name the input goes by inside the function. Whatever list you pass in, the body refers to it as tokens.
    : list[str] is a type hint. It says the input should be a list whose items are strings, such as ["the", "cat", "sat"].

    -> float is the return type hint. It says the function hands back a float, a number with a decimal point, like 0.75. The ratio is a fraction, which is why it's a float rather than an int.
    """
    types = len(set(tokens))
    total = len(tokens)
    return types / total if total > 0 else 0.0
