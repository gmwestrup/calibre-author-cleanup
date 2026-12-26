---
name: Wrong match (missed duplicate, bad merge, or bad split)
about: The tool grouped names it shouldn't, missed names it should have grouped, or split/kept a multi-author string wrongly
labels: matching
---

**What it did** (paste the rows from `author_review.csv`, or the author names and the group/confidence the tool gave them)

**What it should have done**

**The names** (anonymize if you like, but keep the shape: initials, punctuation, accents, comma order, suffixes, separators)
```
Name as stored in Calibre
Another variant
```

**Type of problem** (missed duplicate / wrong merge / wrong canonical spelling / glued authors not split / wrong confidence level)

**Settings used** (`--threshold`, `--gray`, or defaults)

**Version** (`pip show calibre-author-cleanup`)
