
import duckdb
from types import SimpleNamespace

from src.benchmark.persistence import BenchmarkPersistence


def create_test_database(path):

    with duckdb.connect(str(path)) as connection:

        connection.execute("""
            CREATE TABLE sat_instances (
                instance_id VARCHAR PRIMARY KEY,
                instance_name VARCHAR NOT NULL,
                source VARCHAR,
                file_path VARCHAR,
                num_variables INTEGER,
                num_clauses INTEGER,
                known_status VARCHAR,
                sha256 VARCHAR,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        connection.execute("""
            CREATE TABLE solver_runs (
                run_id VARCHAR PRIMARY KEY,
                instance_id VARCHAR NOT NULL,
                solver_name VARCHAR NOT NULL,
                solver_version VARCHAR,
                status VARCHAR,
                runtime_ms DOUBLE,
                exit_code INTEGER,
                started_at TIMESTAMP,
                completed_at TIMESTAMP,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        connection.execute("""
            CREATE TABLE solver_metrics (
                metric_id VARCHAR PRIMARY KEY,
                run_id VARCHAR NOT NULL,
                metric_name VARCHAR NOT NULL,
                metric_value DOUBLE,
                metric_unit VARCHAR,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)


def test_register_instance(tmp_path):

    database = tmp_path / "test.duckdb"
    cnf = tmp_path / "sample.cnf"
    cnf.write_text("p cnf 2 1\n1 -2 0\n")

    create_test_database(database)

    persistence = BenchmarkPersistence(database)

    instance_id = persistence.register_instance(
        "sample.cnf",
        str(cnf),
        2,
        1,
    )

    assert instance_id is not None

    # Registering identical content should reuse the instance.
    second_id = persistence.register_instance(
        "another-name.cnf",
        str(cnf),
        2,
        1,
    )

    assert instance_id == second_id

    with duckdb.connect(str(database)) as connection:
        count = connection.execute(
            "SELECT COUNT(*) FROM sat_instances"
        ).fetchone()[0]

    assert count == 1


def test_save_solver_run(tmp_path):

    database = tmp_path / "test.duckdb"
    create_test_database(database)

    persistence = BenchmarkPersistence(database)

    result = SimpleNamespace(
        solver_name="g3",
        status="SAT",
        satisfiable=True,
        runtime_seconds=0.025,
        statistics={
            "conflicts": 2,
            "decisions": 5,
            "propagations": 8,
        },
    )

    run_id = persistence.save_solver_run(
        "test-instance",
        result,
    )

    assert run_id is not None

    with duckdb.connect(str(database)) as connection:

        run_count = connection.execute(
            "SELECT COUNT(*) FROM solver_runs WHERE run_id = ?",
            [run_id],
        ).fetchone()[0]

        metric_count = connection.execute(
            "SELECT COUNT(*) FROM solver_metrics WHERE run_id = ?",
            [run_id],
        ).fetchone()[0]

    assert run_count == 1
    assert metric_count == 4
