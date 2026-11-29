"""
The command line (cli.py)

Target behaviour:

bash
textstats samples/sample.txt                 # summary plus top 10 words
textstats samples/sample.txt --top 20        # top 20 words
textstats samples/sample.txt --ngram 2       # top bigrams too

Example output:

File: samples/sample.txt
Tokens: 4,213   Types: 1,187   Type–token ratio: 0.282

Top 10 words
  the     312
  and     201
  ...

Use argparse. Read the file with Path(path).read_text(encoding="utf-8"). Print a clear error message, not a traceback, when the file doesn’t exist.

"""