
from pathlib import Path
import sys

from database.connection import get_connection


def get_schema_path():
    if getattr(sys, "frozen", False):
        base_path = Path(sys._MEIPASS) / "database"
    else:
        base_path = Path(__file__).resolve().parent

    return base_path / "schema.sql"


def initialize_database():
    schema_path = get_schema_path()

    if not schema_path.exists():
        raise FileNotFoundError(
            f"File schema.sql tidak ditemukan: {schema_path}"
        )

    with open(schema_path, "r", encoding="utf-8") as file:
        schema = file.read()

    connection = get_connection()

    try:
        connection.executescript(schema)
        connection.commit()

        print("Database SIMANIS berhasil dibuat!")
        print("Seluruh tabel berhasil diinisialisasi.")

    except Exception as error:
        connection.rollback()
        print(f"Gagal membuat database: {error}")
        raise

    finally:
        connection.close()


if __name__ == "__main__":
    initialize_database()
