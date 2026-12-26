## What this changes

## Checklist
- [ ] `python tests/test_smoke.py` passes
- [ ] Matching change? I added a case to `tests/test_smoke.py` for the names that were wrong, and one that must NOT be grouped
- [ ] I added a line under `## [Unreleased]` in `CHANGELOG.md` (and did not bump the version)
- [ ] `apply` still does nothing without `--commit`, and fuzzy (medium/low) rows are never pre-approved
- [ ] No personal paths, usernames or real library data in the diff
