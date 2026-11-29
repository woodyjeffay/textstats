import argparse
import sys
from pathlib import Path

from textstats.analysis import ngram_frequencies, tokenise, type_token_ratio, word_frequencies


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="textstats",
        description="Word frequencies, n-grams, and type–token ratio for a .txt file.",
        epilog="Example: textstats samples/sample.txt --top 20 --ngram 2",
    )
    parser.add_argument("filename", help="path to a .txt file")
    parser.add_argument(
        "-t", "--top", type=int, default=10,
        help="how many of the most common items to show (default: 10)",
    )
    parser.add_argument(
        "-n", "--ngram", type=int, default=None,
        help="also show the most common n-grams of this length, e.g. 2 for bigrams",
    )
    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    if args.top < 1:
        parser.error("--top must be at least 1")
    if args.ngram is not None and args.ngram < 1:
        parser.error("--ngram must be at least 1")

    try:
        text = Path(args.filename).read_text(encoding="utf-8")
    except FileNotFoundError:
        sys.exit(f"Error: file '{args.filename}' not found.")
    except UnicodeDecodeError:
        sys.exit(f"Error: '{args.filename}' is not a UTF-8 text file.")
    except IsADirectoryError:
        sys.exit(f"Error: '{args.filename}' is not a UTF-8 text file.")

    tokens = tokenise(text)

    print(f"File: {args.filename}")
    print(
        f"Tokens: {len(tokens):,}   "
        f"Types: {len(set(tokens)):,}   "
        f"Type–token ratio: {type_token_ratio(tokens):.3f}"
    )

    print(f"\nTop {args.top} words")
    for word, count in word_frequencies(tokens, args.top):
        print(f"  {word:<15}{count:>6,}")

    if args.ngram is not None:
        print(f"\nTop {args.top} {args.ngram}-grams")
        for gram, count in ngram_frequencies(tokens, args.ngram, args.top):
            print(f"  {' '.join(gram):<30}{count:>6,}")


if __name__ == "__main__":
    main()