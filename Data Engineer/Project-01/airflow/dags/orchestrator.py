from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta

import sys

sys.path.append('/opt/airflow/api_requests')
from insert_record import main

default_args = {
    'description': 'first ever testing dag',
    'start_date': datetime(2026, 1, 11),
    'catchup': False,
}

dag = DAG(
    dag_id='weather_api_orchestrator',
    default_args=default_args,
    schedule=timedelta(minutes=67)
)

with dag:
    task1 = PythonOperator(
        task_id='dummy_task',
        python_callable=main
    )
