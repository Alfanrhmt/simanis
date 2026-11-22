
import sqlite3
from pathlib import Path

# Lokasi database
DATABASE_PATH = Path(__file__).resolve().parent / "simanis.db"


def get_connection():
    """
    Membuat koneksi ke database SQLite.
    """
    connection = sqlite3.connect(DATABASE_PATH)

    # Mengaktifkan foreign key
    connection.execute("PRAGMA foreign_keys = ON")

    # Mengembalikan hasil query seperti dictionary
    connection.row_factory = sqlite3.Row

    return connection
