# textstats

A command-line tool that reports word frequencies, n-grams, and type–token ratio for any plain-text file.

## Installation

Requires Python 3.11 or later.

```bash
git clone https://github.com/woodyjeffay/textstats.git
cd textstats
python3 -m venv .venv && source .venv/bin/activate
pip install .
```

## Usage

`samples/sample.txt` is the full text of Herman Melville’s *Moby-Dick* (1851, public domain).

```bash
textstats samples/sample.txt                 # summary plus the top 10 words
textstats samples/sample.txt --top 20        # the top 20 words
textstats samples/sample.txt --ngram 2       # the top 10 words and the top 10 bigrams
```

`--top` (`-t`) sets how many items each list shows, and applies to both words and n-grams. `--ngram` (`-n`) adds a list of the most common n-grams of the given length. Both must be at least 1.

Example:

```
$ textstats samples/sample.txt --top 2 --ngram 2
File: samples/sample.txt
Tokens: 212,147   Types: 17,170   Type–token ratio: 0.081

Top 2 words
  the            14,178
  of              6,467

Top 2 2-grams
  of the                         1,840
  in the                         1,146
```

Words and n-grams with equal counts are listed alphabetically.

The file must be UTF-8. If it is missing or in another encoding, `textstats` prints an error and exits.

## Tokenisation rules

- Text is lowercased.
- A token is a run of letters, including accented letters (“café” and “naïve” are single tokens).
- Numbers and underscores are not words and are dropped (“in 1984” gives `in`).
- An apostrophe between letters keeps the word whole, so “don’t” is one token.
- Curly apostrophes (’) are converted to straight ones ('), so “don’t” and “don't” count as the same word.
- Quotation marks around a word are stripped (“'hello'” gives `hello`).
- Hyphens split words, so “well-known” gives `well` and `known`.
- A number joined to letters loses its digits: “2nd’s” gives `nd's`.

## Running the tests

```bash
pip install -e ".[dev]"
pytest
```

## A limitation of type–token ratio

Type–token ratio falls as a text gets longer, because common words keep repeating while new words appear more and more rarely. It is therefore only a fair comparison between texts of similar length.
