
from pathlib import Path
from database.connection import get_connection


def initialize_database():
    schema_path = Path(__file__).resolve().parent / "schema.sql"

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

    finally:
        connection.close()


if __name__ == "__main__":
    initialize_database()
