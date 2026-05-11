"""Command-line entry point for alcove-mirrulations."""

from __future__ import annotations

import argparse

from .loader import MIRRULATIONS_COLLECTION, ingest_mirrulations


def main() -> None:
    parser = argparse.ArgumentParser(
        prog="alcove-mirrulations",
        description="Load local Mirrulations text corpus data into Alcove indexes.",
    )
    parser.add_argument("source", help="Local Mirrulations root, agency, docket, or text-* path")
    parser.add_argument("--agency", action="append", default=[], help="Optional agency filter; repeat as needed")
    parser.add_argument("--collection", default=MIRRULATIONS_COLLECTION)
    parser.add_argument("--jsonl-out", default=None, help="Optional normalized JSONL output path")
    args = parser.parse_args()

    count = ingest_mirrulations(
        source=args.source,
        agencies=args.agency,
        collection_name=args.collection,
        jsonl_out=args.jsonl_out,
    )
    print(f"indexed {count} Mirrulations records into {args.collection}")


if __name__ == "__main__":
    main()
