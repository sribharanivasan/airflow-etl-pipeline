"""Airflow DAG for the sample sales ETL workflow."""
from datetime import datetime, timedelta
from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT / "src"))

from airflow import DAG
from airflow.operators.python import PythonOperator
from sales_etl import run_etl, report_summary

with DAG(
    dag_id="sales_csv_etl",
    description="Validate CSV sales data and load it into SQLite",
    start_date=datetime(2026, 1, 1),
    schedule="@daily",
    catchup=False,
    default_args={
        "owner": "data-engineering",
        "retries": 2,
        "retry_delay": timedelta(minutes=2),
    },
    tags=["etl", "python", "sqlite"],
) as dag:
    load_sales = PythonOperator(
        task_id="extract_validate_load",
        python_callable=run_etl,
    )

    summarize_sales = PythonOperator(
        task_id="report_summary",
        python_callable=report_summary,
    )

    load_sales >> summarize_sales
