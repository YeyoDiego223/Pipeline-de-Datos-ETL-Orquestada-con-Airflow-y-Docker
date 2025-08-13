from airflow import DAG
from airflow.operators.bash_operator import BashOperator
from datetime import datetime, timedelta

# Argumentos por defecto para el DAG
default_args = {
    'owner': 'airflow',
    'depends_on_past': False,
    'email_on_failure': False,
    'email_on_retry': False,
    'retries': 1,
    'retry_delay': timedelta(minutes=1),
}

with DAG(
    dag_id='pipeline_final_starwars_postgres', # Nuevo nombre
    description='Pipeline ETL que carga datos de Star Wars a PostgreSQL',
    start_date=datetime(2025, 8, 12),
    schedule_interval='@daily',
    default_args=default_args,
    catchup=False,
    tags=['proyecto_final'],
) as dag:

    # Tarea 1: Ejecutar el script de extracción
    extract_task = BashOperator(
        task_id='extraer_datos_api',
        # Usamos la ruta completa dentro del contenedor
        bash_command='python /usr/local/airflow/dags/extract.py'
    )

    # Tarea 2: Ejecutar el script de transformación y carga a la BD
    transform_load_task = BashOperator(
        task_id='transformar_y_cargar_a_postgres',
        bash_command='python /usr/local/airflow/dags/transform.py'
    )

    # Definimos el orden de las tareas
    extract_task >> transform_load_task