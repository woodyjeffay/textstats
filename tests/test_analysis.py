"""
Tests (tests/)

Aim for 10–15 small tests. Each should check one behaviour on a tiny input where you can work out the answer by hand:

python
from textstats.analysis import tokenise, type_token_ratio

def test_tokenise_lowercases_and_strips_punctuation():
    assert tokenise("The cat. The DOG!") == ["the", "cat", "the", "dog"]

def test_ttr_counts_unique_tokens():
    assert type_token_ratio(["a", "b", "a", "a"]) == 0.5

Cases worth covering:

Punctuation, capitals, and apostrophes in tokenise
An empty string and a string of only punctuation
Ties in frequency counts (decide on an order and test it, e.g. alphabetical)
ngrams when n is larger than the number of tokens, and when n is 1
An empty token list in type_token_ratio
The CLI on a temporary file. pytest’s built-in tmp_path fixture creates one, and capsys captures what was printed.

Run them with:

bash
pytest

A worthwhile habit: write a test first, watch it fail, then write the code that makes it pass.
"""