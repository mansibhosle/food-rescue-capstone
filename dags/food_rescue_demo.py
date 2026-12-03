"""Optional Airflow 2.x example. Mount the repository in the worker and set FOOD_RESCUE_ROOT."""
import os
from datetime import datetime
from airflow import DAG
from airflow.operators.bash import BashOperator
with DAG("food_rescue_demo",start_date=datetime(2025,1,1),schedule="@weekly",catchup=False) as dag:
    run=BashOperator(task_id="validate_forecast_allocate",bash_command='cd "$FOOD_RESCUE_ROOT" && python run.py',env={"FOOD_RESCUE_ROOT":os.environ.get("FOOD_RESCUE_ROOT","/opt/airflow/food-rescue")},append_env=True)
    test=BashOperator(task_id="quality_tests",bash_command='cd "$FOOD_RESCUE_ROOT" && python -m unittest test_demo',env={"FOOD_RESCUE_ROOT":os.environ.get("FOOD_RESCUE_ROOT","/opt/airflow/food-rescue")},append_env=True)
    run >> test
