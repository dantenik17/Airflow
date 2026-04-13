from datetime import datetime, timedelta

from airflow import DAG
from airflow.operators.bash import BashOperator

with DAG(
    dag_id="spark_csv_to_hdfs_table",
    schedule_interval="@daily",
    start_date=datetime(2026, 1, 1),
    catchup=False,
    default_args={
        "retries": 1,
        "retry_delay": timedelta(minutes=5),
    },
    tags=["spark", "etl"],
) as dag:

    run_spark_etl = BashOperator(
        task_id="run_spark_etl",
        bash_command=(
            "python /opt/airflow/scripts/spark_read_csv.py "
            "--input /opt/airflow/data/sales_report.csv "
            "--database sales_db "
            "--table sales_table "
            "--hdfs-root /opt/airflow/hdfs"
        ),
    )

    run_spark_etl
