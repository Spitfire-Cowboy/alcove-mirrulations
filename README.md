# alcove-mirrulations

Standalone public Mirrulations loader for Alcove.

This package keeps Regulations.gov mirror parsing outside `alcove-search` core. It reads local Mirrulations `text-*` directories, normalizes docket, document, comment, and extracted attachment text into Alcove retrieval records, and can index those records through an installed Alcove backend.

## Install

```bash
pip install -e .
```

## Usage

```bash
alcove-mirrulations data/raw/mirrulations --agency EPA --jsonl-out data/processed/mirrulations.jsonl
alcove-mirrulations data/raw/mirrulations --collection regulatory_test_docs
```

The loader reads local files only. It does not download data, call hosted services, or require credentials.
