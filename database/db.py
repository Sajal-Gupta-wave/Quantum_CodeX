
import sqlite3
import json
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent / "weaveops.db"


def get_connection():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def initialize_database():
    with get_connection() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS orders (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                order_name TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        connection.execute("""
            CREATE TABLE IF NOT EXISTS specifications (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                order_id INTEGER NOT NULL,
                field_name TEXT NOT NULL,
                value TEXT,
                status TEXT NOT NULL,
                source_page INTEGER,
                evidence TEXT,
                issue TEXT,
                clarification_question TEXT,
                critical INTEGER DEFAULT 1,
                FOREIGN KEY(order_id) REFERENCES orders(id)
            )
        """)


def create_order(order_name, specifications):
    with get_connection() as connection:
        cursor = connection.execute(
            "INSERT INTO orders (order_name) VALUES (?)",
            (order_name,)
        )

        order_id = cursor.lastrowid

        for spec in specifications:
            connection.execute("""
                INSERT INTO specifications (
                    order_id, field_name, value, status,
                    source_page, evidence, issue,
                    clarification_question, critical
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                order_id,
                spec.field_name,
                spec.value,
                spec.status,
                spec.source_page,
                spec.evidence,
                spec.issue,
                spec.clarification_question,
                int(spec.critical)
            ))

        return order_id


def get_orders():
    with get_connection() as connection:
        rows = connection.execute(
            "SELECT * FROM orders ORDER BY id DESC"
        ).fetchall()

        return [dict(row) for row in rows]


def get_order_specifications(order_id):
    with get_connection() as connection:
        rows = connection.execute(
            "SELECT * FROM specifications WHERE order_id = ?",
            (order_id,)
        ).fetchall()

        return [dict(row) for row in rows]


def update_specification(specification_id, value, status):
    with get_connection() as connection:
        connection.execute("""
            UPDATE specifications
            SET value = ?, status = ?
            WHERE id = ?
        """, (value, status, specification_id))

