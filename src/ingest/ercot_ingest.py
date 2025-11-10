"""Minimal ingestion stub.

Usage:
  python -m src.ingest.ercot_ingest --bootstrap
"""
import argparse

def bootstrap():
    # TODO: wire up real ERCOT fetch -> normalize -> DB insert
    print("Bootstrapping: create seed zones, set up baseline data (placeholder).")

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--bootstrap", action="store_true", help="Seed DB with basic reference data")
    args = parser.parse_args()
    if args.bootstrap:
        bootstrap()

if __name__ == "__main__":
    main()
