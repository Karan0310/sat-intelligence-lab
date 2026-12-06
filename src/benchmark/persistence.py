
import hashlib
import uuid
from datetime import datetime, timedelta, timezone
from importlib.metadata import PackageNotFoundError, version
from pathlib import Path
import json

import duckdb


class BenchmarkPersistence:

    def __init__(self, database_path="data/sat_lab.duckdb"):
        self.database_path = str(database_path)

    def register_instance(
        self,
        instance_name: str,
        file_path: str,
        num_variables: int,
        num_clauses: int,
        known_status: str | None = None,
        source: str = "DIMACS",
    ) -> str:

        path = Path(file_path)
        sha256 = hashlib.sha256(path.read_bytes()).hexdigest()

        with duckdb.connect(self.database_path) as connection:

            existing = connection.execute(
                "SELECT instance_id FROM sat_instances WHERE sha256 = ?",
                [sha256],
            ).fetchone()

            if existing:
                return existing[0]

            instance_id = str(uuid.uuid4())

            connection.execute(
                """
                INSERT INTO sat_instances (
                    instance_id,
                    instance_name,
                    source,
                    file_path,
                    num_variables,
                    num_clauses,
                    known_status,
                    sha256
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                """,
                [
                    instance_id,
                    instance_name,
                    source,
                    str(path),
                    num_variables,
                    num_clauses,
                    known_status,
                    sha256,
                ],
            )

        return instance_id


    def save_instance_features(
        self,
        instance_id: str,
        features: dict,
    ) -> None:

        with duckdb.connect(self.database_path) as connection:

            connection.execute(
                """
                INSERT INTO instance_features (
                    instance_id,
                    total_literals,
                    used_variables,
                    unused_variables,
                    positive_literals,
                    negative_literals,
                    positive_literal_ratio,
                    negative_literal_ratio,
                    average_clause_length,
                    minimum_clause_length,
                    maximum_clause_length,
                    clause_variable_ratio,
                    unit_clauses,
                    empty_clauses,
                    horn_clauses,
                    horn_clause_ratio,
                    average_variable_occurrence,
                    maximum_variable_occurrence,
                    clause_length_distribution,
                    variable_occurrence_frequency
                )
                VALUES (
                    ?, ?, ?, ?, ?, ?, ?, ?, ?, ?,
                    ?, ?, ?, ?, ?, ?, ?, ?, ?, ?
                )
                ON CONFLICT (instance_id) DO UPDATE SET
                    total_literals = EXCLUDED.total_literals,
                    used_variables = EXCLUDED.used_variables,
                    unused_variables = EXCLUDED.unused_variables,
                    positive_literals = EXCLUDED.positive_literals,
                    negative_literals = EXCLUDED.negative_literals,
                    positive_literal_ratio = EXCLUDED.positive_literal_ratio,
                    negative_literal_ratio = EXCLUDED.negative_literal_ratio,
                    average_clause_length = EXCLUDED.average_clause_length,
                    minimum_clause_length = EXCLUDED.minimum_clause_length,
                    maximum_clause_length = EXCLUDED.maximum_clause_length,
                    clause_variable_ratio = EXCLUDED.clause_variable_ratio,
                    unit_clauses = EXCLUDED.unit_clauses,
                    empty_clauses = EXCLUDED.empty_clauses,
                    horn_clauses = EXCLUDED.horn_clauses,
                    horn_clause_ratio = EXCLUDED.horn_clause_ratio,
                    average_variable_occurrence = EXCLUDED.average_variable_occurrence,
                    maximum_variable_occurrence = EXCLUDED.maximum_variable_occurrence,
                    clause_length_distribution = EXCLUDED.clause_length_distribution,
                    variable_occurrence_frequency = EXCLUDED.variable_occurrence_frequency
                """,
                [
                    instance_id,
                    features["total_literals"],
                    features["used_variables"],
                    features["unused_variables"],
                    features["positive_literals"],
                    features["negative_literals"],
                    features["positive_literal_ratio"],
                    features["negative_literal_ratio"],
                    features["average_clause_length"],
                    features["minimum_clause_length"],
                    features["maximum_clause_length"],
                    features["clause_variable_ratio"],
                    features["unit_clauses"],
                    features["empty_clauses"],
                    features["horn_clauses"],
                    features["horn_clause_ratio"],
                    features["average_variable_occurrence"],
                    features["maximum_variable_occurrence"],
                    json.dumps(features["clause_length_distribution"]),
                    json.dumps(features["variable_occurrence_frequency"]),
                ],
            )


    def save_solver_run(self, instance_id: str, result) -> str:

        run_id = str(uuid.uuid4())
        completed_at = datetime.now(timezone.utc)
        started_at = completed_at - timedelta(
            seconds=result.runtime_seconds
        )

        try:
            solver_version = version("python-sat")
        except PackageNotFoundError:
            solver_version = None

        runtime_ms = result.runtime_seconds * 1000

        with duckdb.connect(self.database_path) as connection:

            connection.execute(
                """
                INSERT INTO solver_runs (
                    run_id,
                    instance_id,
                    solver_name,
                    solver_version,
                    status,
                    runtime_ms,
                    exit_code,
                    started_at,
                    completed_at
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                [
                    run_id,
                    instance_id,
                    result.solver_name,
                    solver_version,
                    result.status,
                    runtime_ms,
                    0,
                    started_at,
                    completed_at,
                ],
            )

            metrics = {
                "runtime_ms": (runtime_ms, "milliseconds"),
            }

            for name, value in (result.statistics or {}).items():
                if isinstance(value, (int, float)) and not isinstance(value, bool):
                    metrics[name] = (float(value), "count")

            for metric_name, (metric_value, metric_unit) in metrics.items():
                connection.execute(
                    """
                    INSERT INTO solver_metrics (
                        metric_id,
                        run_id,
                        metric_name,
                        metric_value,
                        metric_unit
                    )
                    VALUES (?, ?, ?, ?, ?)
                    """,
                    [
                        str(uuid.uuid4()),
                        run_id,
                        metric_name,
                        metric_value,
                        metric_unit,
                    ],
                )

        return run_id
