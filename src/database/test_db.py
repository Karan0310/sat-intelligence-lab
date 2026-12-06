from connection import get_connection


def test_database():
    con = get_connection()

    try:
        con.execute("""
            INSERT INTO sat_instances (
                instance_id,
                instance_name,
                source,
                num_variables,
                num_clauses,
                known_status
            )
            VALUES (?, ?, ?, ?, ?, ?)
            ON CONFLICT (instance_id) DO NOTHING
        """, [
            "test-instance-001",
            "Database Connection Test",
            "local-test",
            10,
            20,
            "UNKNOWN"
        ])

        result = con.execute("""
            SELECT instance_id, instance_name, num_variables, num_clauses
            FROM sat_instances
            WHERE instance_id = ?
        """, ["test-instance-001"]).fetchone()

        print("Database test successful!")
        print("Retrieved record:", result)

    finally:
        con.close()


if __name__ == "__main__":
    test_database()
