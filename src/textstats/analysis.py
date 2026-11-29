import re
from collections import Counter

WORD = re.compile(r"[^\W\d_]+(?:'[^\W\d_]+)*")

def tokenise(text: str) -> list[str]:
    """Tokenise the text"""
    text = text.lower().replace("’", "'")
    return WORD.findall(text)

def word_frequencies(tokens: list[str], top: int | None = None) -> list[tuple[str, int]]:
    """Return the most common words with their counts."""
    return sorted(Counter(tokens).most_common(top), key=lambda x: (-x[1], x[0]))

def ngrams(tokens: list[str], n: int) -> list[tuple[str, ...]]:
    """Return every run of n consecutive tokens."""
    # Fails when n < 1
    if n < 1:
        raise ValueError("n must be a positive integer")
    return [tuple(tokens[i:i+n]) for i in range(len(tokens)-n+1)]


def ngram_frequencies(tokens: list[str], n: int, top: int | None = None) -> list[tuple[tuple[str, ...], int]]:
    """Return the most common n-grams with their counts."""
    grams = ngrams(tokens, n)
    return sorted(Counter(grams).items(), key=lambda x: (-x[1], x[0]))[:top]

def type_token_ratio(tokens: list[str]) -> float:
    """Unique tokens (types) divided by total tokens."""
    types = len(set(tokens))
    total = len(tokens)
    return types / total if total > 0 else 0.0
