# Security

## What this tool can change

`calibre-author-cleanup` edits author metadata in your Calibre library.
It does this only through `calibredb set_metadata`; it never edits
`metadata.db` or your book files directly.

- **Nothing is written without `--commit`.** `apply` is a dry run by
  default and prints exactly what would change.
- **Back up first.** Copy `metadata.db` (or the whole library) before a
  `--commit` run, and stop any other program that has the library open
  (Calibre-Web, Calibre-Web Automated, the Calibre GUI). Writing to a
  library another process is using can corrupt it.
- Co-authors on multi-author books are preserved, and every rewrite is
  limited to the author names you approved in `author_review.csv`.

## Your data stays local

The tool makes no network calls. It reads your author list through
`calibredb` (or a text file you give it) and writes three plain files
in the folder you run it from:

- `author_review.csv`
- `always_merge.txt`
- `never_merge.txt`

These contain names from your library. They are listed in `.gitignore`
so they are not committed by accident, but double-check before you
attach one to an issue or pull request and anonymize it if you like.

## Handling untrusted input

`author_review.csv` is data you edit by hand. The tool runs
`calibredb` with an argument list (no shell), so names containing quotes
or other special characters are not interpreted by a shell. Still, only
`--commit` a CSV you reviewed yourself.

## Reporting a vulnerability

Please use GitHub's private reporting: **Security -> Report a
vulnerability** on this repository. Include what you found and how to
reproduce it. Please don't open a public issue for security problems.
