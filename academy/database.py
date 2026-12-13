"""SQLite persistence for practice data and learner progress."""

from __future__ import annotations

import sqlite3
import time
from contextlib import closing
from pathlib import Path
from typing import Any

from .config import DATA_DIR

PROGRESS_LEVEL = "class"


class AcademyDatabase:
    """Own database setup and persistence operations for the academy."""

    def __init__(self, data_dir: Path = DATA_DIR) -> None:
        self.data_dir = data_dir
        self.practice_path = data_dir / "practice.db"
        self.progress_path = data_dir / "progress.db"

    def initialize(self) -> None:
        """Create the database directory and initialize both SQLite files."""
        self.data_dir.mkdir(parents=True, exist_ok=True)
        if not self.practice_path.exists():
            self._create_practice_database()
        self._create_progress_database()

    def _create_practice_database(self) -> None:
        """Seed a small relational dataset for local SQL exercises."""
        with closing(sqlite3.connect(self.practice_path)) as connection:
            connection.executescript(
                """
                CREATE TABLE customers (
                    customer_id INTEGER PRIMARY KEY,
                    name TEXT NOT NULL,
                    email TEXT NOT NULL,
                    country TEXT NOT NULL,
                    signup_date TEXT NOT NULL
                );

                CREATE TABLE products (
                    product_id INTEGER PRIMARY KEY,
                    product_name TEXT NOT NULL,
                    category TEXT NOT NULL,
                    unit_price REAL NOT NULL
                );

                CREATE TABLE orders (
                    order_id INTEGER PRIMARY KEY,
                    customer_id INTEGER NOT NULL,
                    order_date TEXT NOT NULL,
                    status TEXT NOT NULL,
                    total_amount REAL NOT NULL,
                    FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
                );

                CREATE TABLE order_items (
                    order_item_id INTEGER PRIMARY KEY,
                    order_id INTEGER NOT NULL,
                    product_id INTEGER NOT NULL,
                    quantity INTEGER NOT NULL,
                    unit_price REAL NOT NULL,
                    FOREIGN KEY (order_id) REFERENCES orders(order_id),
                    FOREIGN KEY (product_id) REFERENCES products(product_id)
                );

                INSERT INTO customers VALUES
                    (1, 'Alice Johnson', 'alice@example.com', 'USA', '2024-11-10'),
                    (2, 'Bob Smith', 'bob@example.com', 'UK', '2025-01-15'),
                    (3, 'Leyla Mammadova', 'leyla@example.com', 'Azerbaijan', '2025-02-20'),
                    (4, 'Carlos Diaz', 'carlos@example.com', 'USA', '2025-03-05'),
                    (5, 'Emma Muller', 'emma@example.com', 'Germany', '2025-04-12');

                INSERT INTO products VALUES
                    (101, 'Mechanical Keyboard', 'Electronics', 120.00),
                    (102, 'USB-C Hub', 'Electronics', 45.00),
                    (103, 'Standing Desk Mat', 'Office', 60.00),
                    (104, 'Data Engineering Book', 'Books', 55.00),
                    (105, '4K Monitor', 'Electronics', 420.00);

                INSERT INTO orders VALUES
                    (1, 1, '2025-01-20', 'completed', 165.00),
                    (2, 1, '2025-03-10', 'completed', 420.00),
                    (3, 2, '2025-02-14', 'cancelled', 60.00),
                    (4, 3, '2025-04-01', 'completed', 175.00),
                    (5, 3, '2025-05-18', 'completed', 120.00),
                    (6, 4, '2025-06-02', 'completed', 465.00),
                    (7, 5, '2025-06-15', 'pending', 55.00);

                INSERT INTO order_items VALUES
                    (1, 1, 101, 1, 120.00),
                    (2, 1, 102, 1, 45.00),
                    (3, 2, 105, 1, 420.00),
                    (4, 3, 103, 1, 60.00),
                    (5, 4, 101, 1, 120.00),
                    (6, 4, 104, 1, 55.00),
                    (7, 5, 101, 1, 120.00),
                    (8, 6, 105, 1, 420.00),
                    (9, 6, 102, 1, 45.00),
                    (10, 7, 104, 1, 55.00);
                """
            )
            connection.commit()

    def _create_progress_database(self) -> None:
        """Create the progress table if this is the first run."""
        with closing(sqlite3.connect(self.progress_path)) as connection:
            connection.execute(
                """
                CREATE TABLE IF NOT EXISTS module_progress (
                    skill_id TEXT NOT NULL,
                    level TEXT NOT NULL,
                    practice_passed INTEGER NOT NULL DEFAULT 0,
                    quiz_passed INTEGER NOT NULL DEFAULT 0,
                    updated_at TEXT NOT NULL,
                    PRIMARY KEY (skill_id, level)
                )
                """
            )
            connection.commit()

    def get_schema_info(self) -> list[dict[str, Any]]:
        """Return table columns and row counts for the practice database."""
        with closing(self._connect_practice_read_only()) as connection:
            cursor = connection.cursor()
            table_names = [
                row[0]
                for row in cursor.execute(
                    "SELECT name FROM sqlite_master WHERE type='table' ORDER BY name"
                ).fetchall()
            ]
            schema = []
            for table_name in table_names:
                escaped_name = table_name.replace('"', '""')
                columns = [
                    {"name": column[1], "type": column[2], "pk": bool(column[5])}
                    for column in cursor.execute(
                        f'PRAGMA table_info("{escaped_name}")'
                    ).fetchall()
                ]
                row_count = cursor.execute(
                    f'SELECT COUNT(*) FROM "{escaped_name}"'
                ).fetchone()[0]
                schema.append(
                    {
                        "table": table_name,
                        "columns": columns,
                        "row_count": row_count,
                    }
                )
            return schema

    def get_progress(self) -> dict[str, dict[str, Any]]:
        """Read saved class progress in the shape used by the web client."""
        with closing(sqlite3.connect(self.progress_path)) as connection:
            connection.row_factory = sqlite3.Row
            rows = connection.execute("SELECT * FROM module_progress").fetchall()

        return {
            f"{row['skill_id']}:{row['level']}": {
                "practice_passed": bool(row["practice_passed"]),
                "quiz_passed": bool(row["quiz_passed"]),
                "updated_at": row["updated_at"],
            }
            for row in rows
        }

    def save_progress(
        self,
        class_id: str,
        practice_passed: bool | None = None,
        quiz_passed: bool | None = None,
    ) -> None:
        """Save completion flags without clearing a flag already earned."""
        with closing(sqlite3.connect(self.progress_path)) as connection:
            existing = connection.execute(
                "SELECT practice_passed, quiz_passed FROM module_progress "
                "WHERE skill_id=? AND level=?",
                (class_id, PROGRESS_LEVEL),
            ).fetchone()
            previous_practice = bool(existing[0]) if existing else False
            previous_quiz = bool(existing[1]) if existing else False
            new_practice = int(
                practice_passed
                if practice_passed is not None
                else previous_practice
            )
            new_quiz = int(
                quiz_passed if quiz_passed is not None else previous_quiz
            )
            updated_at = time.strftime("%Y-%m-%d %H:%M:%S")
            connection.execute(
                """
                INSERT INTO module_progress (
                    skill_id, level, practice_passed, quiz_passed, updated_at
                )
                VALUES (?, ?, ?, ?, ?)
                ON CONFLICT(skill_id, level) DO UPDATE SET
                    practice_passed = excluded.practice_passed,
                    quiz_passed = excluded.quiz_passed,
                    updated_at = excluded.updated_at
                """,
                (
                    class_id,
                    PROGRESS_LEVEL,
                    new_practice,
                    new_quiz,
                    updated_at,
                ),
            )
            connection.commit()

    def reset_progress(self) -> None:
        """Clear saved progress without changing the practice dataset."""
        with closing(sqlite3.connect(self.progress_path)) as connection:
            connection.execute("DELETE FROM module_progress")
            connection.commit()

    def execute_read_only(
        self, query: str, row_limit: int | None = 200
    ) -> tuple[list[str], list[list[Any]]]:
        """Run one read-only SQL statement and return its columns and rows."""
        with closing(self._connect_practice_read_only()) as connection:
            cursor = connection.execute(query)
            columns = [description[0] for description in cursor.description or []]
            rows = cursor.fetchmany(row_limit) if row_limit is not None else cursor.fetchall()
            return columns, [list(row) for row in rows]

    def _connect_practice_read_only(self) -> sqlite3.Connection:
        """Open practice data in read-only mode so labs cannot modify it."""
        return sqlite3.connect(
            f"file:{self.practice_path}?mode=ro",
            uri=True,
        )
