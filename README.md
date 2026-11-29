# textdata

A command-line tool that reads a .txt file and returns word frequencies, n-grams, and type–token ratio, with pytest tests

## Installation

        cd /tmp
        git clone https://github.com/woodyjeffay/textstats.git
        cd textstats
        python3 -m venv .venv && source .venv/bin/activate
        pip install ".[dev]"
        pytest
        textstats samples/sample.txt

## Use

        textstats sample.txt

By default, this returns the top 10 ngrams of size 1

        textstats sample.txt --top 2 --ngrams 3

Returns the top 2 ngrams of size 3

## Tokenisation

Currently tokenisation is simply by words

I intend to introduce some more rules for tokenisation