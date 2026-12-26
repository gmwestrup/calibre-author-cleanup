#!/usr/bin/env python3
"""Smoke test for calibre-author-cleanup. Plain asserts, no pytest needed:

    pip install rapidfuzz
    python tests/test_smoke.py
"""
import csv
import os
import pathlib
import sys
import tempfile
import types

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from calibre_author_cleanup import cli  # noqa: E402


def test_normalization():
    same = ["J.R.R. Tolkien", "J. R. R. Tolkien", "JRR Tolkien", "Tolkien, J. R. R."]
    assert len({cli.norm_key(n) for n in same}) == 1, "initials styles should collapse"
    assert cli.norm_key("José Saramago") == cli.norm_key("Jose Saramago")
    assert cli.norm_key("King, Stephen") == cli.norm_key("stephen  king")
    # suffixes must stay distinct so Jr. never auto-merges
    assert cli.norm_key("Robert Jordan") != cli.norm_key("Robert Jordan Jr.")


def test_glued_split():
    assert cli.looks_glued("John Smith and Jane Doe")
    assert cli.looks_glued("Neil Gaiman; Terry Pratchett")
    assert not cli.looks_glued("Stephen King")
    assert cli.split_glued("Neil Gaiman; Terry Pratchett") == ["Neil Gaiman", "Terry Pratchett"]


def test_clustering():
    counts = {"Stephen King": 50, "stephen king": 1, "King, Stephen": 2,
              "Brandon Sanderson": 30, "Brandon Sandersen": 1,
              "Robert Jordan": 14, "Robert Jordan Jr.": 1,
              "Isaac Asimov": 40}
    groups, _ = cli.cluster(counts, threshold=93, gray=86, never_pairs=set())
    by_variants = {frozenset(v): conf for conf, v in groups}
    king = frozenset({"Stephen King", "stephen king", "King, Stephen"})
    assert by_variants.get(king) == cli.HIGH
    assert any("Brandon Sandersen" in g and "Brandon Sanderson" in g for g in by_variants)
    assert not any("Isaac Asimov" in g for g in by_variants), "unique author must not be grouped"
    assert cli.pick_canonical(list(king), counts) == "Stephen King"


def test_scan_writes_review_csv():
    with tempfile.TemporaryDirectory() as d:
        old = os.getcwd()
        os.chdir(d)
        try:
            pathlib.Path("a.txt").write_text("Stephen King\nKing, Stephen\nNeil Gaiman; Terry Pratchett\n",
                                             encoding="utf-8")
            cli.do_scan(types.SimpleNamespace(authors_file="a.txt", library=None,
                                              threshold=93, gray=86))
            rows = list(csv.DictReader(open("author_review.csv", encoding="utf-8")))
        finally:
            os.chdir(old)
    kinds = {r["confidence"] for r in rows}
    assert {"high", "glued"} <= kinds, kinds
    assert any(r["confidence"] == "high" and r["action"] == "merge" for r in rows)


if __name__ == "__main__":
    for name, fn in sorted(globals().items()):
        if name.startswith("test_") and callable(fn):
            fn()
            print("ok ", name)
    print("all smoke tests passed")
