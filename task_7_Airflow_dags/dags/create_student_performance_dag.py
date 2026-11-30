from datetime import datetime
from airflow import DAG
from airflow.operators.python import PythonOperator

from main import (
    get_connection, create_schema, create_table, fill_data_mart,
)


def _drop_mart():
    conn = get_connection()
    try:
        with conn.cursor() as cur:
            cur.execute("DROP TABLE IF EXISTS dmr.analytics_student_performance;")
        conn.commit()
    finally:
        conn.close()


def _build_mart():
    conn = get_connection()
    try:
        create_schema(conn)
        create_table(conn)
        fill_data_mart(conn)
    finally:
        conn.close()


with DAG(
    dag_id="create_analytics_student_performance",
    start_date=datetime(2026, 1, 1),
    schedule=None,
    catchup=False,
    tags=["dmr", "student_performance"],
) as dag:

    drop_task = PythonOperator(task_id="drop_mart", python_callable=_drop_mart)
    build_task = PythonOperator(task_id="build_mart", python_callable=_build_mart)

    drop_task >> build_task