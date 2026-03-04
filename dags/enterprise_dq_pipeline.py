from airflow import DAG
from airflow.operators.bash import BashOperator
from datetime import datetime

default_args = {
    "owner": "yogaraj",
    "start_date": datetime(2026, 1, 1),
    "retries": 1,
}

with DAG(
    dag_id="enterprise_dq_pipeline",
    default_args=default_args,
    schedule_interval=None,
    catchup=False,
    tags=["data-engineering", "dbt", "quality"],
) as dag:

    ingestion = BashOperator(
        task_id="run_ingestion",
        bash_command="python /opt/airflow/ingestion/incremental_loader.py",
    )

    dbt_run = BashOperator(
        task_id="run_dbt_models",
        bash_command="cd /opt/airflow/dq_dbt && dbt run",
    )

    dbt_test = BashOperator(
        task_id="run_dbt_tests",
        bash_command="cd /opt/airflow/dq_dbt && dbt test",
    )

    ingestion >> dbt_run >> dbt_test