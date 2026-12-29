# Contributing to reelpull

Thanks for taking a look! Small, focused changes are easiest to review.

## Quick start

```bash
git clone https://github.com/apc9nine/reelpull
cd reelpull
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -e ".[dev]"
pytest
```

## Ways to help

- **Report a link that fails** — open an issue with the URL and the full output.
- **Add a platform or flag** — keep it small and add a test.
- **Improve the README** — examples and screenshots are welcome.
- **Star the repo** — it's the easiest way to help others find it.

## Pull requests

1. Fork, branch from `main`, keep the change focused.
2. Add or update a test in `tests/`.
3. Make sure `pytest` passes and `python -m build && twine check dist/*` is clean.
4. Describe what changed and why.

## Code style

- Python 3.9+ compatible, standard library first.
- Keep functions small; no new runtime dependencies without a good reason.
- Docstrings on public functions.

By contributing you agree your work is licensed under the MIT License.
