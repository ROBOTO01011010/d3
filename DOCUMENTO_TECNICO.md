# Documento Técnico - Práctica Final
## Sistemas Distribuidos III - Comunicación entre Contenedores Docker

---

## 1. Descripción de la Arquitectura

El sistema implementado sigue una arquitectura cliente-servidor distribuida utilizando contenedores Docker. La arquitectura está compuesta por dos componentes principales que se ejecutan de forma independiente en contenedores separados:

### Componentes del Sistema

1. **Servicio Web (Backend)**: API REST desarrollada en Python utilizando Flask
2. **Cliente**: Script Python que consume los servicios de la API

Ambos componentes se comunican a través de una red Docker personalizada llamada `red-distribuida`, simulando un entorno distribuido real donde los servicios pueden estar en diferentes máquinas o contenedores.

### Diagrama de Arquitectura

```
┌─────────────────────────────────────────┐
│         Red Docker: red-distribuida     │
│                                         │
│  ┌──────────────┐      ┌─────────────┐ │
│  │   Servidor   │◄────►│   Cliente   │ │
│  │  (Flask API) │      │  (Python)   │ │
│  │  Puerto 5000 │      │             │ │
│  └──────────────┘      └─────────────┘ │
│                                         │
└─────────────────────────────────────────┘
```

---

## 2. Rol de Cada Contenedor

### 2.1 Contenedor del Servidor (`mi-api-server`)

**Rol**: Proveedor de servicios REST

**Responsabilidades**:
- Exponer una API REST con dos endpoints principales
- Procesar solicitudes HTTP del cliente
- Retornar respuestas en formato JSON
- Mantener el servicio disponible en el puerto 5000

**Características técnicas**:
- **Imagen base**: `python:3.9-slim`
- **Framework**: Flask
- **Puerto expuesto**: 5000
- **Variables de entorno**: `MENSAJE_HOLA` (personaliza el mensaje del endpoint `/hello`)

### 2.2 Contenedor del Cliente

**Rol**: Consumidor de servicios REST

**Responsabilidades**:
- Conectarse al servicio web mediante HTTP
- Consumir los endpoints `/hello` y `/time`
- Mostrar las respuestas recibidas
- Manejar errores de conexión

**Características técnicas**:
- **Imagen base**: `python:3.9-slim`
- **Librería**: `requests` para peticiones HTTP
- **Variables de entorno**: `API_URL` (dirección del servicio, por defecto: `http://mi-api-server:5000`)

---

## 3. Flujo de Comunicación Cliente-Servicio

El flujo de comunicación sigue estos pasos:

1. **Inicialización de la red**: Se crea una red Docker personalizada (`red-distribuida`) que permite la comunicación entre contenedores.

2. **Despliegue del servidor**: 
   - Se construye la imagen del servidor desde su Dockerfile
   - Se ejecuta el contenedor del servidor con el nombre `mi-api-server`
   - El servidor queda escuchando en el puerto 5000 dentro de la red

3. **Despliegue del cliente**:
   - Se construye la imagen del cliente desde su Dockerfile
   - Se ejecuta el contenedor del cliente conectado a la misma red
   - El cliente espera 2 segundos para asegurar que el servidor esté listo

4. **Comunicación HTTP**:
   ```
   Cliente → GET http://mi-api-server:5000/hello → Servidor
   Servidor → {"mensaje": "...", "origen": "Desde Docker"} → Cliente
   
   Cliente → GET http://mi-api-server:5000/time → Servidor
   Servidor → {"hora_actual": "..."} → Cliente
   ```

5. **Resolución de nombres**: Docker DNS resuelve automáticamente el nombre `mi-api-server` a la IP del contenedor dentro de la red, permitiendo la comunicación sin necesidad de conocer la IP real.

---

## 4. Decisiones Técnicas Relevantes

### 4.1 Elección del Puerto 5000

**Decisión**: Exponer el servicio en el puerto 5000

**Justificación**: 
- Puerto estándar para aplicaciones Flask en desarrollo
- No requiere privilegios de administrador
- Suficientemente alejado de puertos del sistema (1-1024)

**Exposición del puerto**: Se utiliza `EXPOSE 5000` en el Dockerfile y `host='0.0.0.0'` en Flask para que el servicio sea accesible desde fuera del contenedor, no solo desde localhost.

### 4.2 Uso de Variables de Entorno

**Decisión**: Implementar configuración mediante variables de entorno

**Justificación**:
- Permite personalizar el comportamiento sin modificar el código
- Facilita la configuración en diferentes entornos (desarrollo, producción)
- Sigue las mejores prácticas de "12-Factor App"
- Permite cambiar el mensaje del endpoint `/hello` sin reconstruir la imagen

**Implementación**:
- Servidor: `MENSAJE_HOLA` para personalizar el mensaje
- Cliente: `API_URL` para configurar la dirección del servicio

### 4.3 Comunicación mediante Nombre de Contenedor

**Decisión**: Usar el nombre del contenedor (`mi-api-server`) en lugar de `localhost` o IP

**Justificación**:
- Docker DNS resuelve automáticamente los nombres de contenedores en la misma red
- Más legible y mantenible que usar direcciones IP
- Simula un entorno distribuido real donde los servicios se identifican por nombre
- Permite escalabilidad: si se cambia la IP del contenedor, el nombre sigue funcionando

### 4.4 Red Docker Personalizada

**Decisión**: Crear una red Docker personalizada en lugar de usar la red por defecto

**Justificación**:
- Aísla los contenedores de esta aplicación de otros contenedores
- Permite control granular sobre la comunicación entre contenedores
- Facilita la gestión y el debugging
- Simula mejor un entorno de producción donde las redes están segmentadas

### 4.5 Espera de 2 segundos en el Cliente

**Decisión**: Implementar `time.sleep(2)` antes de realizar las peticiones

**Justificación**:
- Asegura que el servidor esté completamente iniciado antes de recibir peticiones
- Evita errores de conexión en la primera ejecución
- Solución simple para un entorno de demostración (en producción se usarían health checks)

### 4.6 Imagen Base Python 3.9-slim

**Decisión**: Usar `python:3.9-slim` como imagen base

**Justificación**:
- Imagen ligera que reduce el tamaño de las imágenes finales
- Incluye solo lo esencial de Python, sin herramientas de desarrollo innecesarias
- Versión estable y ampliamente soportada
- Reduce el tiempo de construcción y despliegue

---

## 5. Estructura de Archivos

### Servidor (`server/`)

- **app.py**: Implementación de la API REST con Flask
  - Endpoint `/hello`: Retorna mensaje personalizado
  - Endpoint `/time`: Retorna hora actual
  - Configuración para escuchar en todas las interfaces (0.0.0.0)

- **Dockerfile**: Definición de la imagen del servidor
  - Instala Flask
  - Expone puerto 5000
  - Configura variable de entorno `MENSAJE_HOLA`

### Cliente (`client/`)

- **client.py**: Script que consume la API
  - Realiza peticiones GET a ambos endpoints
  - Muestra respuestas en consola
  - Manejo de errores básico

- **Dockerfile**: Definición de la imagen del cliente
  - Instala librería `requests`
  - Ejecuta el script cliente

---

## 6. Evidencia de Funcionamiento

El sistema ha sido probado exitosamente. La ejecución del cliente muestra:

```
--- INICIANDO CLIENTE (Conectando a http://mi-api-server:5000) ---

1. Consumiendo endpoint /hello...
Respuesta: {'mensaje': 'Hola Guillermo desde la API!', 'origen': 'Desde Docker'}

2. Consumiendo endpoint /time...
Respuesta: {'hora_actual': '2026-01-22 04:33:56.686977'}

--- PRUEBA EXITOSA ---
```

Esto demuestra que:
- ✅ Los contenedores se comunican correctamente
- ✅ El servidor responde a las peticiones HTTP
- ✅ Las variables de entorno funcionan correctamente
- ✅ La resolución DNS de Docker funciona
- ✅ La red Docker permite la comunicación entre contenedores

---

## 7. Conclusión

Este proyecto demuestra los conceptos fundamentales de los sistemas distribuidos utilizando Docker:
- **Aislamiento**: Cada componente en su propio contenedor
- **Comunicación**: Red Docker que permite la interacción entre servicios
- **Escalabilidad**: Arquitectura que puede extenderse fácilmente
- **Configuración**: Uso de variables de entorno para flexibilidad

La implementación cumple con todos los requisitos técnicos establecidos y proporciona una base sólida para entender cómo funcionan los sistemas distribuidos en la práctica.
