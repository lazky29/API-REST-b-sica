# Proyecto de Aula - Semana 6: API REST de Gestión de Inventario (En Memoria)

Este proyecto es una API REST funcional desarrollada con **Python** y el framework **FastAPI**, diseñada para la **gestión de inventario de productos, con énfasis en la caducidad**. Los datos se almacenan **completamente en memoria**, lo que significa que se reinician cada vez que la aplicación se detiene y se vuelve a iniciar. Esto cumple con el requisito de no usar una base de datos persistente.

La API incluye operaciones CRUD (Crear, Leer, Actualizar y Eliminar) completas y funcionalidades adicionales para filtrar productos por su fecha de caducidad, manejando solicitudes y respuestas en formato JSON.

## Estructura del Proyecto

El proyecto está organizado de la siguiente manera:

- `main.py`: Archivo principal que inicia la aplicación FastAPI y define los endpoints de la API, incluyendo la lógica de almacenamiento en memoria y las funcionalidades de caducidad.
- `app/schemas.py`: Define los esquemas Pydantic para la validación de datos de entrada y salida (JSON), incluyendo el campo `fecha_caducidad`.
- `app/__init__.py`: Archivo vacío que indica que `app` es un paquete Python.
- `requirements.txt`: Lista de dependencias del proyecto.

## Requisitos Previos

Asegúrate de tener Python 3.8 o superior instalado en tu sistema.

## Instalación y Configuración

1. **Clonar o descargar el proyecto**
   Descarga y extrae los archivos en una carpeta de tu preferencia.

2. **Crear un entorno virtual (opcional pero recomendado)**
   ```bash
   python -m venv venv
   # En Windows:
   venv\Scripts\activate
   # En Linux/Mac:
   source venv/bin/activate
   ```

3. **Instalar dependencias**
   Ejecuta el siguiente comando para instalar las librerías necesarias:
   ```bash
   pip install -r requirements.txt
   ```

## Ejecución de la API

Para iniciar el servidor local, ejecuta el siguiente comando desde la raíz del proyecto:

```bash
uvicorn main:app --reload
```

El servidor se iniciará en `http://127.0.0.1:8000`.

**Importante**: Dado que los datos se almacenan en memoria, cualquier producto que crees se perderá al reiniciar el servidor.

## Documentación Interactiva (Swagger UI)

FastAPI genera documentación interactiva automáticamente. Una vez que el servidor esté en ejecución, puedes acceder a:

- **Swagger UI**: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
- **ReDoc**: [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc)

Desde Swagger UI podrás probar todos los endpoints directamente desde el navegador.

## Endpoints Disponibles (CRUD y Filtros)

| Método | Endpoint | Descripción |
| :--- | :--- | :--- |
| **POST** | `/productos/` | Crea un nuevo producto. |
| **GET** | `/productos/` | Obtiene una lista de todos los productos. Permite filtrar por `caducados=true/false` y `proximos_a_caducar_dias={numero}`. |
| **GET** | `/productos/{id}` | Obtiene los detalles de un producto específico por su ID. |
| **PUT** | `/productos/{id}` | Actualiza la información de un producto existente. |
| **DELETE** | `/productos/{id}` | Elimina un producto por su ID. |

### Ejemplo de JSON para crear un producto (POST)

```json
{
  "nombre": "Leche Fresca",
  "descripcion": "Leche entera UHT",
  "precio": 1.20,
  "stock": 20,
  "fecha_caducidad": "2026-03-31"
}
```

### Ejemplos de uso del endpoint GET `/productos/`

- **Listar todos los productos**: `GET /productos/`
- **Listar productos caducados**: `GET /productos/?caducados=true`
- **Listar productos no caducados**: `GET /productos/?caducados=false`
- **Listar productos próximos a caducar en los próximos 7 días**: `GET /productos/?proximos_a_caducar_dias=7`

## Pruebas de Software (Siguientes Pasos)

Esta API sirve como base sólida para aplicar las pruebas de software (unitarias, de integración, etc.) que se verán más adelante en la asignatura. Puedes utilizar herramientas como **Postman**, **Insomnia** o la librería **pytest** de Python para realizar estas pruebas. La documentación interactiva de Swagger UI también es una excelente herramienta para pruebas manuales.
