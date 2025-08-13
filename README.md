# Proyecto: Pipeline de Datos ETL con Airflow, Docker y PostgreSQL

## Resumen
Este proyecto implementa una pipeline de datos ETL (Extract, Transform, Load) completa. El proceso extrae datos de personajes del universo de Star Wars desde una API pública (SWAPI), los procesa y limpia usando Python, y finalmente los carga en una base de datos PostgreSQL para su posterior análisis.

Todo el entorno está contenerizado con Docker y la ejecución de la pipeline es programada y monitoreada por Apache Airflow.

## Arquitectura
El flujo de datos sigue el siguiente camino:

`API (SWAPI)` -> `Python (Script de Extracción)` -> `Archivo JSON (Data Lake local)` -> `Python (Script de Transformación)` -> `Base de Datos PostgreSQL (Data Warehouse local)`

## Tecnologías Utilizadas
* **Lenguajes:** Python, SQL
* **Base de Datos:** PostgreSQL
* **Orquestación:** Apache Airflow
* **Contenerización:** Docker, Docker Compose

## Cómo Ejecutarlo
1.  Clonar el repositorio.
2.  Asegurarse de que Docker Desktop esté corriendo.
3.  Desde la raíz del proyecto, ejecutar el comando `docker compose up -d`.
4.  Acceder a la interfaz de Airflow en `http://localhost:8088`.
5.  Activar y ejecutar el DAG `pipeline_final_starwars_postgres`.
