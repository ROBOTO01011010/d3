import os
from flask import Flask
from datetime import datetime

app = Flask(__name__)

# Leemos una variable de entorno para personalizar el mensaje
CUSTOM_MSG = os.getenv("MENSAJE_HOLA", "Hola Mundo por defecto")

@app.route('/hello')
def hello():
    return {"mensaje": CUSTOM_MSG, "origen": "Desde Docker"}

@app.route('/time')
def time():
    return {"hora_actual": str(datetime.now())}

if __name__ == '__main__':
    # Importante: host='0.0.0.0' para que sea visible fuera del contenedor
    app.run(host='0.0.0.0', port=5000)
