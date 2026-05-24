# alcove-mirrulations

Standalone public Mirrulations loader for Alcove.

This package keeps Regulations.gov mirror parsing outside `alcove-search` core. It reads local Mirrulations `text-*` directories, normalizes docket, document, comment, and extracted attachment text into Alcove retrieval records, and can index those records through an installed Alcove backend.

## Install

```bash
pip install -e .
```

To enable Alcove indexing support, install the optional extra:

```bash
pip install -e '.[index]'
```

## Usage

```bash
alcove-mirrulations data/raw/mirrulations --agency EPA --jsonl-out data/processed/mirrulations.jsonl
alcove-mirrulations data/raw/mirrulations --collection regulatory_test_docs
```

The loader reads local files only. It does not download data, call hosted services, or require credentials.

## Notes

- Normalization and JSONL export work without a local `alcove` source tree.
- Indexing requires the optional `alcove-search` dependency.
- This repository is licensed under Apache 2.0. See [`LICENSE`](./LICENSE).
