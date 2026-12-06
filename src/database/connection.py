from pathlib import Path
import duckdb

PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATA_DIR = PROJECT_ROOT / "data"
DB_PATH = DATA_DIR / "sat_lab.duckdb"


def get_connection():
    """Open or create the persistent SAT Lab database."""
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    return duckdb.connect(str(DB_PATH))


if __name__ == "__main__":
    con = get_connection()

    try:
        version = con.execute("SELECT version()").fetchone()[0]

        print("DuckDB connection successful!")
        print("DuckDB version:", version)
        print("Database location:", DB_PATH)

    finally:
        con.close()
