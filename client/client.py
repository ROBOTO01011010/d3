import requests
import os
import time

# Usamos el nombre del servicio (no localhost)
BASE_URL = os.getenv("API_URL", "http://mi-api-server:5000")

print(f"--- INICIANDO CLIENTE (Conectando a {BASE_URL}) ---")

# Pequeña espera para asegurar que el server esté listo
time.sleep(2)

try:
    print("\n1. Consumiendo endpoint /hello...")
    r1 = requests.get(f"{BASE_URL}/hello")
    print(f"Respuesta: {r1.json()}")

    print("\n2. Consumiendo endpoint /time...")
    r2 = requests.get(f"{BASE_URL}/time")
    print(f"Respuesta: {r2.json()}")
    
    print("\n--- PRUEBA EXITOSA ---")

except Exception as e:
    print(f"Error de conexión: {e}")
