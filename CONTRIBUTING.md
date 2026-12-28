# Contributing

Thanks for looking at this. The matching rules in `calibre-author-cleanup`
have been shaped by real, messy libraries, and that is the most valuable
kind of contribution it can get.

## The single most useful thing you can do

Open an issue with **a real (anonymized) set of author names the tool
gets wrong**. Concretely:

1. The names exactly as they appear in Calibre (change private details
   if you must, but keep the *shape*: initials, punctuation, accents,
   comma order, suffixes, separators)
2. What the tool did (grouped them, missed them, picked a different
   canonical name, mislabeled the confidence, failed to split a glued
   string)
3. What it should have done

A plain-text list of the names is ideal because it can go straight into
a test. A snippet of `author_review.csv` works too.

## Code contributions

- The whole tool is `calibre_author_cleanup/cli.py`:
  `norm_key` (normalization), `cluster` (exact and fuzzy grouping),
  `pick_canonical` (which spelling wins), `looks_glued` / `split_glued`
  (multi-author strings), `do_scan` and `do_apply`.
- Add a test for any matching change in `tests/test_smoke.py`. It uses
  plain asserts, so no extra tooling is needed:

  ```
  pip install rapidfuzz
  python tests/test_smoke.py
  ```

  Matching fixes that "obviously work" have a habit of regressing an
  earlier case, so please include the name that was wrong plus a name
  that must *not* be grouped.
- Run `python -m py_compile calibre_author_cleanup/cli.py` before opening
  a PR. CI runs this plus the smoke test on Python 3.10 and 3.12.
- Add a line under `## [Unreleased]` in `CHANGELOG.md`. Don't bump the
  version in a PR; releases are cut by the maintainer (see
  [RELEASING.md](RELEASING.md)).

## What NOT to send

- Anything that lets `apply` write without `--commit`, or that skips the
  dry run. Dry-run-by-default is a hard invariant of this project.
- Changes that auto-approve (`merge`) anything below `high` confidence.
  Only names that are identical after normalization (or pairs you
  already approved in `always_merge.txt`) are pre-approved; fuzzy
  matches always need a human decision.
- Changes that make `Jr.`/`Sr.`/`II`-style suffixes merge automatically.
  `Robert Jordan` and `Robert Jordan Jr.` can be two people.
- Anything that ignores `never_merge.txt`. A rejected pair must stay
  rejected on every later scan.
- Real library data, personal paths or usernames in the diff.

## Questions / ideas

Open an issue. If it's a feature idea rather than a bug, a short
description of the real cleanup problem it would help with is more
useful than a spec. This project grows from actual library pain, not
speculative features.
