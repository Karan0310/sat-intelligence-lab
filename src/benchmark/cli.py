
import argparse
import sys
from pathlib import Path

from src.database.connection import DB_PATH
from src.database.init_db import initialize_database
from src.ingestion.dimacs_parser import parse_dimacs
from src.ingestion.ingest import ingest_instance
from src.benchmark.runner import run_benchmark
from src.benchmark.persistence import BenchmarkPersistence
from src.solvers.solver_factory import SUPPORTED_SOLVERS


def main():
    parser = argparse.ArgumentParser(
        description="SAT Intelligence Lab - Solver Benchmark"
    )

    parser.add_argument(
        "--file",
        required=True,
        help="Path to DIMACS CNF instance",
    )

    parser.add_argument(
        "--solvers",
        nargs="+",
        choices=SUPPORTED_SOLVERS,
        default=["g3"],
        help="SAT solvers to benchmark",
    )

    args = parser.parse_args()

    file_path = Path(args.file)

    try:
        # 1. Initialize database schema
        initialize_database()

        # 2. Parse SAT instance
        instance = parse_dimacs(file_path)

        print("\nSAT INSTANCE")
        print("-" * 45)
        print("Name:", file_path.stem)
        print("Variables:", instance.num_variables)
        print("Clauses:", instance.num_clauses)
        print("SHA256:", instance.sha256)

        # 3. Register instance in DuckDB
        ingestion = ingest_instance(
            file_path,
            instance_name=file_path.stem,
            instance=instance,
        )

        instance_id = ingestion["instance_id"]

        print("\nDatabase registration:", ingestion["status"])
        print("Instance ID:", instance_id)

        # 4. Prepare persistence
        persistence = BenchmarkPersistence(
            database_path=DB_PATH
        )

        clauses = [
            list(clause)
            for clause in instance.clauses
        ]

        # 5. Execute benchmarks
        print("\nSOLVER BENCHMARK RESULTS")
        print("-" * 65)

        successful = 0
        failed = 0

        for solver_name in args.solvers:

            try:
                results = run_benchmark(
                    clauses,
                    solver_names=[solver_name],
                )

                for result in results:

                    run_id = persistence.save_solver_run(
                        instance_id,
                        result,
                    )

                    successful += 1

                    print(f"\nSolver: {result.solver_name}")
                    print("Status:", result.status)
                    print(
                        f"Runtime: {result.runtime_seconds:.6f} seconds"
                    )
                    print("Satisfiable:", result.satisfiable)
                    print("Statistics:", result.statistics)
                    print("Run ID:", run_id)

            except Exception as exc:
                failed += 1
                print(
                    f"\nSolver {solver_name} failed: {exc}",
                    file=sys.stderr,
                )

        # 6. Final summary
        print("\n" + "=" * 65)
        print("BENCHMARK SUMMARY")
        print("=" * 65)
        print("Instance:", file_path.stem)
        print("Successful runs:", successful)
        print("Failed runs:", failed)
        print("Database:", DB_PATH)

        return 1 if failed or not successful else 0

    except Exception as exc:
        print(f"\nBenchmark failed: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
