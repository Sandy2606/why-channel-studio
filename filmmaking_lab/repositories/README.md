# External repositories

The repositories are **not stored in this Git repository** (about 1.1 GB, over 17,000 files). They are fetched on demand at exact commits:

```bash
bash filmmaking_lab/catalog/clone.sh /home/claude/external/filmmaking
```

Why a clone script rather than Git submodules:
- Cloning the studio repository stays small and fast.
- No root `.gitmodules` file is added, so existing production files are not touched.
- Each fetch is checked against the pinned commit, and the script prints `VERIFIED` or `FAILED` per repository.

## Changing a pin
1. Edit the commit in `../catalog/repos.tsv` after reviewing the upstream changes.
2. Re-run `clone.sh` into a fresh folder.
3. Update the table and the date in `../catalog/CATALOG.md`.
4. Note the reason in `../tests/`.

## Before installing or running any upstream code
1. Read the code and its dependency list (`package.json`, `pyproject.toml`, install scripts and post-install hooks).
2. Install inside the clone or in a throwaway environment, never inside `why-channel-studio`.
3. Don't give it API keys or paid-service access.
4. Record what was installed, the versions and the result in `../tests/`.
