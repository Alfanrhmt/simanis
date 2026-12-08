
import sqlite3
import os
from pathlib import Path


def get_database_path():
    if getattr(__import__("sys"), "frozen", False):
        # Lokasi database permanen untuk aplikasi .exe
        app_data = Path(
            os.environ.get("LOCALAPPDATA", Path.home())
        ) / "SIMANIS"

        app_data.mkdir(parents=True, exist_ok=True)

        return app_data / "simanis.db"

    # Lokasi database ketika dijalankan melalui Python
    return Path(__file__).resolve().parent / "simanis.db"


DATABASE_PATH = get_database_path()


def get_connection():
    connection = sqlite3.connect(DATABASE_PATH)

    connection.execute("PRAGMA foreign_keys = ON")
    connection.row_factory = sqlite3.Row

    return connection
