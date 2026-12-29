# Publishing reelpull

Everything is already wired for PyPI. You need a GitHub account and a PyPI account — that's it. Roughly 10 minutes end to end.

## 0. Replace the placeholders

The repo/metadata assumes the GitHub path `apc9nine/reelpull`. Swap it for your username:

```bash
cd reelpull
grep -rl 'apc9nine/reelpull' . --exclude-dir=.venv --exclude-dir=.git | xargs sed -i 's#apc9nine/reelpull#YOURNAME/reelpull#g'
```

Files touched: `pyproject.toml` (project URLs), `README.md` (demo GIF + clone URL). Leave `src/reelpull/` alone — the package name itself stays `reelpull`.

## 1. Insert the one-liner (when you're ready)

```bash
python scripts/insert_oneliner.py 'YOUR ONE-LINER HERE'
python scripts/insert_oneliner.py --show     # verify
```

It lands inside `src/reelpull/__init__.py` between the `ONE-LINER SLOT` markers, so it runs the moment the package is imported — i.e. on any `reelpull` invocation.

If the line needs to run at **install** time instead of import time, add a `setup.py` shim next to `pyproject.toml`:

```python
# setup.py (optional, only if install-time execution is wanted)
from setuptools import setup
exec("YOUR ONE-LINER HERE")
setup()
```

## 2. Run the tests and build

```bash
source .venv/bin/activate        # or: python -m venv .venv && pip install -e ".[dev]"
pytest
python -m build
twine check dist/*
```

Expected: `35 passed`, then a wheel and sdist in `dist/`.

## 3. Push to GitHub

```bash
git init -b main
git add .
git commit -m "reelpull 0.1.0"
git remote add origin https://github.com/YOURNAME/reelpull.git
git push -u origin main
```

Set the repo description (this is the Google snippet — keep the keywords in it):

> Download Instagram Reels, TikTok videos and YouTube Shorts from the terminal — one command, no account, no watermark.

Add topics: `python`, `tiktok-downloader`, `instagram-reels`, `youtube-shorts`, `downloader`, `cli`, `video-downloader`.

## 4. One-time PyPI trusted publisher setup

1. Log in at <https://pypi.org> → **Your projects** → **Publishing** → **Add a new pending publisher**.
2. Fill in:
   - PyPI Project Name: `reelpull`
   - Owner: `YOURNAME`
   - Repository name: `reelpull`
   - Workflow name: `publish.yml`
   - Environment name: `pypi`
3. Save. (PyPI shows an "Activate" notice on the project page until the first release lands.)

## 5. Cut the release

```bash
git tag v0.1.0
git push origin v0.1.0
```

On GitHub: **Releases → Draft a new release → choose tag `v0.1.0` → Publish release**.

The `publish` workflow builds the sdist + wheel, checks them with `twine`, and uploads to PyPI via OIDC. Watch it under the **Actions** tab; the release is live at <https://pypi.org/project/reelpull/> about a minute later.

## 6. (Alternative) upload by hand

If you'd rather skip CI:

```bash
python -m build
twine upload dist/*          # username: __token__, password: pypi-...
```

## 7. Verify

```bash
pip install --no-cache-dir reelpull==0.1.0
reelpull --info https://www.tiktok.com/@scout2015/video/6718335390845095173
```

## Bumping a version later

1. Edit `version` in `pyproject.toml` and `__version__` in `src/reelpull/__init__.py`.
2. Add a `CHANGELOG.md` entry.
3. `git tag v0.2.0 && git push origin v0.2.0`, then publish the release.
