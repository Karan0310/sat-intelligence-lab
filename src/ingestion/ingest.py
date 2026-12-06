
from pathlib import Path
import uuid

from src.database.connection import get_connection
from src.ingestion.dimacs_parser import parse_dimacs


def ingest_instance(
    file_path,
    instance_name=None,
    source="local",
    instance=None,
):
    path = Path(file_path).resolve()

    if instance is None:
        instance = parse_dimacs(path)

    if instance_name is None:
        instance_name = path.stem

    con = get_connection()

    try:
        existing = con.execute(
            "SELECT instance_id FROM sat_instances WHERE sha256 = ?",
            [instance.sha256],
        ).fetchone()

        if existing:
            return {
                "status": "duplicate",
                "instance_id": existing[0],
                "sha256": instance.sha256,
            }

        instance_id = str(uuid.uuid4())

        con.execute(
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
                instance.num_variables,
                instance.num_clauses,
                "UNKNOWN",
                instance.sha256,
            ],
        )

        return {
            "status": "inserted",
            "instance_id": instance_id,
            "instance_name": instance_name,
            "num_variables": instance.num_variables,
            "num_clauses": instance.num_clauses,
            "sha256": instance.sha256,
        }

    finally:
        con.close()
