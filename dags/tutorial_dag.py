from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.python import PythonOperator

def hello_world():
    print("Hello Airflow from Docker!")

with DAG(
    dag_id="tutorial_dag",
    schedule_interval="@daily",
    start_date=datetime(2026, 1, 1),
    catchup=False,
    default_args={
        "retries": 1,
        "retry_delay": timedelta(minutes=5),
    },
    tags=["example"],
) as dag:

    greet = PythonOperator(
        task_id="hello_world",
        python_callable=hello_world,
    )

    greet
