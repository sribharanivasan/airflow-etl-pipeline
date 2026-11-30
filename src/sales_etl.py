"""Reusable ETL callable for the Airflow sales DAG."""
import csv
import logging
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CSV_PATH = ROOT / "data" / "raw" / "sales.csv"
DB_PATH = ROOT / "output" / "sales.db"
logger = logging.getLogger(__name__)


def run_etl():
    with CSV_PATH.open(newline="", encoding="utf-8") as handle:
        raw = list(csv.DictReader(handle))

    valid = []
    seen = set()
    for row in raw:
        try:
            order_id = row["order_id"].strip()
            quantity = int(row["quantity"])
            price = round(float(row["unit_price"]), 2)
            if not order_id or order_id in seen or quantity <= 0 or price < 0:
                continue
            seen.add(order_id)
            valid.append((
                order_id, row["order_date"], row["customer_id"],
                row["product"], quantity, price, row["region"],
                round(quantity * price, 2)
            ))
        except (KeyError, ValueError):
            logger.warning("Skipping invalid input row: %s", row)

    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(DB_PATH) as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS sales (
                order_id TEXT PRIMARY KEY, order_date TEXT, customer_id TEXT,
                product TEXT, quantity INTEGER, unit_price REAL,
                region TEXT, revenue REAL
            )
        """)
        connection.execute("DELETE FROM sales")
        connection.executemany("INSERT INTO sales VALUES (?, ?, ?, ?, ?, ?, ?, ?)", valid)

    logger.info("Loaded %d of %d source rows", len(valid), len(raw))
    return len(valid)


def report_summary():
    with sqlite3.connect(DB_PATH) as connection:
        result = connection.execute(
            "SELECT COUNT(*), ROUND(COALESCE(SUM(revenue), 0), 2) FROM sales"
        ).fetchone()
    logger.info("Sales rows=%s total_revenue=%s", result[0], result[1])
    return {"row_count": result[0], "total_revenue": result[1]}
