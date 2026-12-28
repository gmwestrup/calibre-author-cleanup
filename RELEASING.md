# Releasing

Releases are automatic. Bump the version, push to `main`, and GitHub
Actions builds and publishes the release (and creates the `vX.Y.Z` tag
itself). No manual tagging.

Each release has these files attached:

- `calibre-author-cleanup-vX.Y.Z.zip` - the whole project; opens into a
  folder named `calibre-author-cleanup` (no version in the folder name)
- the `.whl` and `.tar.gz` Python builds
- release notes taken from the matching `CHANGELOG.md` section

## Steps (GitHub Desktop)

1. Write your notes under `## [Unreleased]` in `CHANGELOG.md` as you
   work (Added / Changed / Fixed).
2. When ready to release, run (in the repo folder):

   ```
   python tools/bump_version.py 0.2.0
   ```

   Patch (`0.1.1`) for fixes, minor (`0.2.0`) for new features, major
   (`1.0.0`) for breaking changes. It updates `pyproject.toml` and
   `calibre_author_cleanup/__init__.py`, moves the Unreleased notes into
   a new dated `[0.2.0]` section, and fixes the links at the bottom.
3. Review the changes in GitHub Desktop, **Commit to main** (for example
   "Release 0.2.0"), then **Push origin**.
4. Open the **Actions** tab on GitHub. When the *Release* run is green,
   the release is under **Releases**.

## What the workflow checks

- `pyproject.toml` and `__init__.py` have the same `X.Y.Z` version
- `tests/test_smoke.py` passes
- `CHANGELOG.md` has a section for that version (no notes, no release)

If release `vX.Y.Z` already exists the workflow does nothing, so
ordinary pushes are safe. You can also run it by hand from
**Actions -> Release -> Run workflow**.

The separate *CI* workflow runs the tests on Python 3.10 and 3.12 for
every push and pull request.

## If a release run fails

Fix the problem (usually a missing changelog section or mismatched
version), commit, and push again. Nothing was published, so there is
nothing to undo.
