from pathlib import Path
from src.database.connection import get_connection

SCHEMA_PATH = Path(__file__).with_name("schema.sql")


def initialize_database():
    con = get_connection()

    try:
        schema = SCHEMA_PATH.read_text(encoding="utf-8")
        con.execute(schema)

        tables = con.execute("""
            SELECT table_name
            FROM information_schema.tables
            WHERE table_schema = 'main'
            ORDER BY table_name
        """).fetchall()

        print("Database initialized successfully!")
        print("\nTables created:")

        for table in tables:
            print("-", table[0])

    finally:
        con.close()


if __name__ == "__main__":
    initialize_database()
