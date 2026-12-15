
import sqlite3
from pathlib import Path
from contextlib import contextmanager

# Đường dẫn database
DB_PATH = Path(__file__).resolve().parent / "store.db"


@contextmanager
def connect():
    db = sqlite3.connect(DB_PATH)
    db.row_factory = sqlite3.Row

    try:
        yield db
        db.commit()
    except Exception:
        db.rollback()
        raise
    finally:
        db.close()


def init_db():
    with connect() as db:

        db.execute("""
            CREATE TABLE IF NOT EXISTS products (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                price INTEGER NOT NULL,
                image TEXT
            )
        """)

        db.execute("""
            CREATE TABLE IF NOT EXISTS orders (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                customer TEXT NOT NULL,
                total INTEGER NOT NULL
            )
        """)

        db.execute("""
            CREATE TABLE IF NOT EXISTS order_items (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                order_id INTEGER,
                product_id INTEGER,
                quantity INTEGER,
                price INTEGER
            )
        """)

        count = db.execute(
            "SELECT COUNT(*) FROM products"
        ).fetchone()[0]

        if count == 0:
            db.executemany("""
                INSERT INTO products (name, price, image)
                VALUES (?, ?, ?)
            """, [
                ("Home Jersey", 1500000, "home.jpg"),
                ("Away Jersey", 1400000, "away.jpg"),
                ("Training Shirt", 900000, "training.jpg")
            ])


if __name__ == "__main__":
    init_db()
    print("Database ready!")
