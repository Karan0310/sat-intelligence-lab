import argparse
import json

from src.ingestion.ingest import ingest_instance


def main():
    parser = argparse.ArgumentParser(
        description="Import a DIMACS SAT instance into SAT Intelligence Lab"
    )

    parser.add_argument("file", help="Path to DIMACS CNF file")
    parser.add_argument("--name", help="Instance name")
    parser.add_argument("--source", default="local")

    args = parser.parse_args()

    result = ingest_instance(
        args.file,
        instance_name=args.name,
        source=args.source
    )

    print(json.dumps(result, indent=4))


if __name__ == "__main__":
    main()
