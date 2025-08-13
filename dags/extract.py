import requests
import json


# --- PASO 1: EXTRACCION ---
print("Iniciando la extraccion de datos...")

personajes_crudos = []

for i in range(1, 11):
    url = f"https://swapi.dev/api/people/{i}/"

    try:
        respone = requests.get(url, verify=False)

        if respone.status_code == 200:
            data = respone.json()
            personajes_crudos.append(data)
            print(f"Datos del personaje {i} ({data['name']}) obtenidos correctamente.")
        else:
            print(f"Error al obtener datos del personaje {i}. Código: {respone.status_code}")

    except requests.exceptions.RequestException as e:
        print(f"Error de conexión para el personaje {i}: {e}")

print(f"\nExtraccion finalizada. Se obtiuvieron datos de {len(personajes_crudos)} personajes.")

# --- PASO 2: CARGAR AL "DATA LAKE" ---
print("\nGuardando datos crudos en el 'Data Lake' (archivo local)...")

with open('/usr/local/airflow/dags/datos_crudos.json', 'w') as archivo_json:
    json.dump(personajes_crudos, archivo_json, indent=4)

print("Datos guardados exitosamente en 'datos_crudos.json'")