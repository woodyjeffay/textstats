import pytest
from textstats.analysis import ngram_frequencies, ngrams, tokenise, type_token_ratio, word_frequencies

@pytest.mark.parametrize(
    "text, expected",
    [
        ("The cat.", ["the", "cat"]),
        ("Don't stop", ["don't", "stop"]),
        ("Don’t", ["don't"]),
        ("'hello'", ["hello"]),
        ("well-known", ["well", "known"]),
        ("in 1984", ["in"]),
        ("café naïve", ["café", "naïve"]),
        ("", []),
        ("!!! ...", []),
    ],
)

def test_tokenise(text, expected):
    assert tokenise(text) == expected

def test_word_frequencies_counts_and_orders():
    tokens = ["the", "cat", "the", "dog", "the", "cat"]
    assert word_frequencies(tokens) == [("the", 3), ("cat", 2), ("dog", 1)]

def test_word_frequencies_breaks_ties_at_top_cutoff():
    assert word_frequencies(["pear", "fig", "apple"], top=2) == [("apple", 1), ("fig", 1)]

def test_word_frequencies_breaks_ties_alphabetically():
    tokens = ["pear", "apple", "fig", "apple", "pear", "fig"]
    assert word_frequencies(tokens) == [("apple", 2), ("fig", 2), ("pear", 2)]


def test_word_frequencies_top_limits_results():
    tokens = ["a", "a", "a", "b", "b", "c"]
    assert word_frequencies(tokens, top=2) == [("a", 3), ("b", 2)]


def test_word_frequencies_top_larger_than_vocabulary():
    assert word_frequencies(["a", "b"], top=10) == [("a", 1), ("b", 1)]


def test_word_frequencies_empty():
    assert word_frequencies([]) == []



# --- ngrams ---

def test_ngrams_bigrams():
    tokens = ["the", "cat", "sat", "on", "the", "mat"]
    assert ngrams(tokens, 2) == [
        ("the", "cat"),
        ("cat", "sat"),
        ("sat", "on"),
        ("on", "the"),
        ("the", "mat"),
    ]

def test_ngrams_trigrams():
    assert ngrams(["a", "b", "c", "d"], 3) == [("a", "b", "c"), ("b", "c", "d")]


def test_ngrams_n_equals_one_gives_single_word_tuples():
    assert ngrams(["a", "b"], 1) == [("a",), ("b",)]


def test_ngrams_n_equals_length_gives_one_ngram():
    assert ngrams(["a", "b", "c"], 3) == [("a", "b", "c")]


def test_ngrams_n_longer_than_tokens_gives_empty_list():
    assert ngrams(["a", "b"], 3) == []


def test_ngrams_empty_tokens():
    assert ngrams([], 2) == []


@pytest.mark.parametrize("n", [0, -1])
def test_ngrams_rejects_n_below_one(n):
    with pytest.raises(ValueError):
        ngrams(["a", "b"], n)


# --- ngram_frequencies ---

def test_ngram_frequencies_counts_and_breaks_ties():
    tokens = ["the", "cat", "the", "cat", "the", "dog"]
    assert ngram_frequencies(tokens, 2) == [
        (("cat", "the"), 2),
        (("the", "cat"), 2),
        (("the", "dog"), 1),
    ]

def test_ngram_frequencies_top_limits_results():
    tokens = ["the", "cat", "the", "cat", "the", "dog"]
    assert ngram_frequencies(tokens, 2, top=1) == [(("cat", "the"), 2)]


def test_ngram_frequencies_empty():
    assert ngram_frequencies([], 2) == []

# --- type_token_ratio ---

def test_ttr_basic():
    # 4 tokens, 3 types (the, cat, dog)
    assert type_token_ratio(["the", "cat", "the", "dog"]) == 0.75


def test_ttr_all_unique_is_one():
    assert type_token_ratio(["a", "b", "c"]) == 1.0


def test_ttr_all_the_same():
    # 4 tokens, 1 type
    assert type_token_ratio(["a", "a", "a", "a"]) == 0.25


def test_ttr_non_terminating_decimal():
    # 3 tokens, 2 types: 2/3 = 0.666...
    assert type_token_ratio(["a", "b", "a"]) == pytest.approx(2 / 3)


def test_ttr_empty_is_zero():
    assert type_token_ratio([]) == 0.0


def test_ttr_returns_float():
    assert isinstance(type_token_ratio([]), float)
    assert isinstance(type_token_ratio(["a"]), float)