import json
import psycopg2 # La librería que acabamos de añadir para hablar con PostgreSQL

# --- PARÁMETROS DE CONEXIÓN A LA BASE DE DATOS ---
# Estos datos coinciden con lo que configuramos en docker-compose.yaml
db_params = {
    "host": "airflow-postgres", # Este es el nombre del servicio de postgres en Docker
    "database": "airflow",
    "user": "airflow",
    "password": "airflow",
    "port": "5432" # El puerto estándar de PostgreSQL
}

def transform_and_load():
    """
    Función principal que lee, transforma y carga los datos en PostgreSQL.
    """
    print("Iniciando el proceso de transformación y carga...")

    # --- LECTURA DESDE EL "DATA LAKE" ---
    with open('/usr/local/airflow/dags/datos_crudos.json', 'r') as f:
        personajes_crudos = json.load(f)

    # --- TRANSFORMACIÓN DE LOS DATOS (igual que antes) ---
    personajes_limpios = []
    for personaje in personajes_crudos:
        personaje_transformado = {
            "nombre": personaje.get('name', 'N/A'),
            "altura_cm": personaje.get('height', 'N/A'),
            "peso_kg": personaje.get('mass', 'N/A'),
            "color_pelo": personaje.get('hair_color', 'N/A'),
        }
        personajes_limpios.append(personaje_transformado)
    
    print(f"Transformación completada para {len(personajes_limpios)} personajes.")

    # --- CARGA AL "DATA WAREHOUSE" (PostgreSQL) ---
    conn = None # Inicializamos la conexión como nula
    try:
        # 1. Conectarse a la base de datos
        print("Conectando a la base de datos PostgreSQL...")
        conn = psycopg2.connect(**db_params)
        cur = conn.cursor() # Creamos un "cursor" para ejecutar comandos

        # 2. Crear la tabla si no existe
        # Es una buena práctica para que el script se pueda ejecutar muchas veces
        create_table_query = """
        CREATE TABLE IF NOT EXISTS personajes_starwars (
            id SERIAL PRIMARY KEY,
            nombre VARCHAR(255),
            altura_cm VARCHAR(10),
            peso_kg VARCHAR(10),
            color_pelo VARCHAR(50)
        );
        """
        cur.execute(create_table_query)
        print("Tabla 'personajes_starwars' asegurada.")

        # 3. Insertar los datos limpios en la tabla
        print("Insertando datos...")
        insert_query = """
        INSERT INTO personajes_starwars (nombre, altura_cm, peso_kg, color_pelo) 
        VALUES (%s, %s, %s, %s);
        """
        for personaje in personajes_limpios:
            # Usamos una tupla con los valores en el orden correcto
            data_tuple = (
                personaje['nombre'], 
                personaje['altura_cm'], 
                personaje['peso_kg'], 
                personaje['color_pelo']
            )
            cur.execute(insert_query, data_tuple)
        
        # 4. Confirmar los cambios en la base de datos
        conn.commit()
        print(f"¡Éxito! {len(personajes_limpios)} registros insertados en la base de datos.")

    except (Exception, psycopg2.DatabaseError) as error:
        print(f"Error durante el proceso de base de datos: {error}")
    finally:
        # 5. Cerrar la conexión, sin importar si hubo error o no
        if conn is not None:
            cur.close()
            conn.close()
            print("Conexión a la base de datos cerrada.")

# --- Punto de entrada para ejecutar el script ---
# Esto permite que Airflow llame a la función directamente
if __name__ == "__main__":
    transform_and_load()