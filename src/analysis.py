def tokenise(text: str) -> list[str]:
    """Lowercase the text and split it into word tokens."""
    """Tokenising is where the real decisions are. Write them down in the README. Is “don’t” one token or two? Do you keep both straight (') and curly (’) apostrophes? Are numbers words? A regular expression such as re.findall(r"[a-z]+(?:['’][a-z]+)*", text.lower()) is a reasonable start.
N-grams: zip(*(tokens[i:] for i in range(n))) produces them in one line. Work out why it works before using it.
Type–token ratio: len(set(tokens)) / len(tokens). Decide what an empty file should return rather than letting it divide by zero. """

def word_frequencies(tokens: list[str], top: int | None = None) -> list[tuple[str, int]]:
    """Return (word, count) pairs, most common first."""

def ngrams(tokens: list[str], n: int) -> list[tuple[str, ...]]:
    """Return every run of n consecutive tokens."""

def ngram_frequencies(tokens: list[str], n: int, top: int | None = None) -> list[tuple[tuple[str, ...], int]]:
    """Return the most common n-grams with their counts."""

def type_token_ratio(tokens: list[str]) -> float:
    """Unique tokens (types) divided by total tokens."""