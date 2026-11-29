import sys

import pytest

from textstats.cli import main


def run_cli(monkeypatch, capsys, *args):
    """Run main() as if typed on the command line; return what it printed."""
    monkeypatch.setattr(sys, "argv", ["textstats", *args])
    main()
    return capsys.readouterr().out


@pytest.fixture
def sample(tmp_path):
    path = tmp_path / "sample.txt"
    path.write_text("The cat sat on the mat. The cat slept.", encoding="utf-8")
    return path


def test_summary_line(monkeypatch, capsys, sample):
    # 9 tokens, 6 types (the, cat, sat, on, mat, slept)
    out = run_cli(monkeypatch, capsys, str(sample))
    assert "Tokens: 9" in out
    assert "Types: 6" in out
    assert "Type–token ratio: 0.667" in out


def test_top_words_listed_in_order(monkeypatch, capsys, sample):
    out = run_cli(monkeypatch, capsys, str(sample))
    assert out.index("the") < out.index("cat") < out.index("mat")


def test_top_limits_word_list(monkeypatch, capsys, sample):
    out = run_cli(monkeypatch, capsys, str(sample), "--top", "2")
    word_section = out.split("Top 2 words")[1]
    assert "the" in word_section
    assert "cat" in word_section
    assert "slept" not in word_section


def test_ngrams_hidden_by_default(monkeypatch, capsys, sample):
    out = run_cli(monkeypatch, capsys, str(sample))
    assert "-grams" not in out


def test_ngrams_shown_with_flag(monkeypatch, capsys, sample):
    out = run_cli(monkeypatch, capsys, str(sample), "--ngram", "2")
    assert "Top 10 2-grams" in out
    assert "the cat" in out


def test_empty_file(monkeypatch, capsys, tmp_path):
    path = tmp_path / "empty.txt"
    path.write_text("", encoding="utf-8")
    out = run_cli(monkeypatch, capsys, str(path))
    assert "Tokens: 0" in out
    assert "Type–token ratio: 0.000" in out


def test_missing_file_exits_with_message(monkeypatch, capsys, tmp_path):
    missing = tmp_path / "nope.txt"
    with pytest.raises(SystemExit) as excinfo:
        run_cli(monkeypatch, capsys, str(missing))
    assert "not found" in str(excinfo.value.code)


def test_non_utf8_file_exits_with_message(monkeypatch, capsys, tmp_path):
    path = tmp_path / "latin1.txt"
    path.write_bytes("café".encode("latin-1"))
    with pytest.raises(SystemExit) as excinfo:
        run_cli(monkeypatch, capsys, str(path))
    assert "UTF-8" in str(excinfo.value.code)


@pytest.mark.parametrize("flag", ["--top", "--ngram"])
def test_rejects_values_below_one(monkeypatch, capsys, sample, flag):
    with pytest.raises(SystemExit) as excinfo:
        run_cli(monkeypatch, capsys, str(sample), flag, "0")
    assert excinfo.value.code == 2
    assert "must be at least 1" in capsys.readouterr().err