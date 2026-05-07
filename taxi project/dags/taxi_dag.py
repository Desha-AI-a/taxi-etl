from airflow import DAG
from airflow.operators.bash import BashOperator
from datetime import datetime


with DAG(
    dag_id="taxi_pipeline",
    start_date=datetime(2024, 1, 1),
    schedule_interval=None,
    catchup=False,
) as dag:

    test_task = BashOperator(
        task_id="check_postgres_task",
        bash_command="echo Airflow DAG is working successfully"
    )