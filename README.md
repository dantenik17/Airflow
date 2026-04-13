# Apache Airflow Local Docker Project

This project runs Apache Airflow locally using Docker and Docker Compose.

## Requirements

- Docker
- Docker Compose v2 or later

## Start Airflow

1. Open a terminal in `d:\Airflow`
2. Build the custom Airflow image with Spark support:

```powershell
docker compose build
```

3. Initialize the Airflow database and create the admin user:

```powershell
docker compose up airflow-init
```

4. Start the scheduler and webserver:

```powershell
docker compose up
```

4. Open the Airflow UI:

- http://localhost:8080

5. Login with:

- Username: `admin`
- Password: `admin`

## Example DAG

The sample DAG is located at `dags/tutorial_dag.py`.

## Spark ETL DAG

A PySpark ETL DAG is available at `dags/spark_etl_dag.py`. It reads CSV data from `data/sales_report.csv`, writes a Spark database under `hdfs/`, and creates a Spark table named `sales_db.sales_table`.

## Stop Airflow

```powershell
docker compose down
```
