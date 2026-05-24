# Contributing

Thanks for your interest in `alcove-mirrulations`.

## Development setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e '.[dev]'
pytest -q
```

If you want to exercise Alcove indexing locally, install the optional extra:

```bash
pip install -e '.[dev,index]'
```

## Contribution guidelines

- Keep the loader standalone and corpus-focused.
- Prefer small, well-tested changes.
- Preserve the ability to normalize/export JSONL without requiring a local Alcove checkout.
- Add or update tests for behavior changes.
