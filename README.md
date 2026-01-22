# Práctica Final - Sistemas Distribuidos III
## Comunicación entre Contenedores Docker

Este proyecto implementa un sistema distribuido básico utilizando Docker, donde dos contenedores se comunican a través de una red Docker personalizada.

## Estructura del Proyecto

```
practica_final/
├── server/
│   ├── app.py          # API REST con Flask
│   └── Dockerfile      # Imagen del servidor
├── client/
│   ├── client.py       # Cliente que consume la API
│   └── Dockerfile      # Imagen del cliente
└── README.md           # Este archivo
```

## Requisitos Previos

- Docker instalado y funcionando
- Terminal/CMD con acceso a Docker

## Instrucciones de Ejecución

### 1. Crear la red Docker

```bash
docker network create red-distribuida
```

### 2. Construir las imágenes

```bash
# Construir imagen del servidor
docker build -t imagen-api ./server

# Construir imagen del cliente
docker build -t imagen-cliente ./client
```

### 3. Ejecutar el servidor

```bash
docker run -d --name mi-api-server --network red-distribuida imagen-api
```

### 4. Ejecutar el cliente

```bash
docker run --rm --network red-distribuida imagen-cliente
```

## Endpoints de la API

- **GET /hello**: Retorna un mensaje personalizado configurado mediante variable de entorno
- **GET /time**: Retorna la hora actual del servidor

## Variables de Entorno

### Servidor
- `MENSAJE_HOLA`: Mensaje personalizado para el endpoint `/hello` (por defecto: "Hola Guillermo desde la API!")

### Cliente
- `API_URL`: URL del servicio API (por defecto: "http://mi-api-server:5000")

## Limpieza

Para detener y eliminar los contenedores y la red:

```bash
# Detener y eliminar el contenedor del servidor
docker stop mi-api-server
docker rm mi-api-server

# Eliminar la red
docker network rm red-distribuida

# (Opcional) Eliminar las imágenes
docker rmi imagen-api imagen-cliente
```
