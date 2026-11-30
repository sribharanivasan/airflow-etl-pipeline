# Apache Airflow ETL Pipeline

A local orchestration project that schedules a CSV-to-SQLite sales ETL workflow with Apache Airflow. It demonstrates a DAG, task dependencies, retries, logging, and a reusable Python ETL module.

## Workflow

`extract_validate_load` → `report_summary`

The first task reads the sample sales CSV, validates rows, and loads clean records into SQLite. The second task queries the loaded table and logs a summary.

## Requirements

- Python 3.10+
- Apache Airflow (install with the constraints file matching your Python and Airflow versions)
- SQLite

## Installation

Create and activate a virtual environment, then install Airflow with the official constraints file:

```bash
python -m venv .venv
source .venv/bin/activate
export AIRFLOW_VERSION=2.10.5
export PYTHON_VERSION="$(python -c 'import sys; print(f"{sys.version_info.major}.{sys.version_info.minor}")')"
pip install "apache-airflow==${AIRFLOW_VERSION}" --constraint "https://raw.githubusercontent.com/apache/airflow/constraints-${AIRFLOW_VERSION}/constraints-${PYTHON_VERSION}.txt"
```

Use a Python version supported by the selected Airflow release. On Windows, a Linux environment such as WSL2 is a practical option. See the official [Airflow installation documentation](https://airflow.apache.org/docs/apache-airflow/stable/installation/index.html).

## Configure and run

From the project root:

```bash
export AIRFLOW_HOME="$(pwd)/airflow"
export PYTHONPATH="$(pwd)/src:${PYTHONPATH}"
airflow db migrate
airflow standalone
```

The standalone command prints local login details. Open `http://localhost:8080`, sign in, and enable the `sales_csv_etl` DAG.

The DAG is in `dags/sales_etl_dag.py`. The pipeline writes its SQLite database to `output/sales.db`.

## Tests

```bash
python -m unittest discover -s tests -v
```

## Data

The included sales records are fictional sample data.

## Production considerations

For production, use a managed metadata database, secrets backend, remote logs, alerting, incremental loading, and a proper analytical warehouse rather than local SQLite.
