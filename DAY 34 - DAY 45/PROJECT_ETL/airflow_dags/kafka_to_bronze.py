from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime
import subprocess
import glob       # pattern matching => name pattern is expanded into a list of names matching that pattern

default_args = {
    'start_date': datetime(2025, 1, 1),
    'retries': 1,
}

def run_spark_job():
    jars = glob.glob("/opt/pyspark_apps/jars/*.jar") #+ glob.glob("/opt/pyspark_apps/jars/kafka-spark-jars/*.jar")
    jars_str = ",".join(jars)

    cmd = [
    "spark-submit",
    "--jars", jars_str,
    # "--packages", "org.apache.spark:spark-sql-kafka-0-10_2.12:3.5.0",
    "/opt/pyspark_apps/spark_streaming_kafka_to_bronze.py",
    "kafka:9092",
    "customer_events,product_events,order_events",
    "/opt/data_lake/bronze/events"
]

    result = subprocess.run(cmd, capture_output=True, text=True)
    print(result.stdout)
    if result.returncode != 0:
        print(result.stderr)
        raise Exception("Spark job failed")

with DAG(
    dag_id='kafka_to_bronze_streaming_python_operator',
    default_args=default_args,
    schedule_interval='@daily',
    catchup=False
) as dag:

    run_streaming = PythonOperator(
        task_id='run_spark_streaming_job',
        python_callable=run_spark_job
    )
