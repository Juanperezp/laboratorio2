# Sistema de Gestión de Personal y Formación - Laboratorio 2

## (Todo el codigo funcional esta en la rama desarrollo)

## 1. Información General
- **Nombre del proyecto:** Sistema de Gestión de Personal y Formación
- **Integrantes:** 
  - Juan Diego Perez Perez
  - Valentina Zapata Alvarez 
- **Asignatura:** Aplicaciones y Servicios Web
- **Fecha:** 11 Abril 2026

## 2. Descripción del Sistema
Sistema web desarrollado con FastAPI que permite gestionar la información del personal de laboratorios y su formación académica, con persistencia en base de datos PostgreSQL.

### Entidades implementadas:
- **Personal:** gestiona la información general de las personas
- **Formacion:** gestiona la información académica de cada persona

### Arquitectura por capas:
- **models:** modelos SQLAlchemy que representan las tablas
- **schemas:** esquemas Pydantic para validar datos de entrada y salida
- **crud:** funciones para interactuar con la base de datos
- **api:** endpoints REST organizados mediante routers
- **db:** configuración de la conexión a PostgreSQL

## 3. Configuración del Entorno

### Crear entorno virtual
```bash
python -m venv venv
```
### Activar entorno virtual
```bash
venv\Scripts\activate
```

### Instalar dependencias
```bash
pip install -r requirements.txt
```
## 4. Configuración de la Base de Datos
- Motor: PostgreSQL
- Host: 190.248.28.132
- Puerto: 3010
- Base de datos: dbapps
- Schema asignado: grupo_11
- Archivo de configuración: app/db/database.py

## 5. Ejecución del Proyecto

```bash
uvicorn main:app --reload
```

- URL de la API: http://127.0.0.1:8000
- Documentación Swagger: http://127.0.0.1:8000/docs

## 6. Endpoints Implementados

### Personal
| Método | Endpoint | Descripción |
|--------|----------|-------------|
| POST | /personal/ | Crear persona |
| GET | /personal/ | Listar personas |
| GET | /personal/{id} | Obtener persona por id |
| PUT | /personal/{id} | Actualizar persona |
| DELETE | /personal/{id} | Eliminar persona |

### Formacion
| Método | Endpoint | Descripción |
|--------|----------|-------------|
| POST | /formacion/ | Crear formacion |
| GET | /formacion/ | Listar formaciones |
| GET | /formacion/{id} | Obtener formacion por id |
| PUT | /formacion/{id} | Actualizar formacion |
| DELETE | /formacion/{id} | Eliminar formacion |


## 7. Evidencias de Funcionamiento

### Swagger
![swagger](imagenes/swagger.png)
![swagger](imagenes/swagger_2.png)

### POST Personal - Crear
![post personal](imagenes/post_personal.png)

### GET Personal - Listar
![get personal listar](imagenes/get_personal_listar.png)

### PUT Personal - Actualizar
![put personal](imagenes/put_persona_Actualizar.png)

### POST Formacion - Crear
![post formacion 1](imagenes/post_formacion_1.png)
![post formacion 2](imagenes/post_formacion_2.png)
![post formacion 3](imagenes/post_formacion_3.png)

## 8. Control de Versiones
- **Repositorio:** https://github.com/Juanperezp/laboratorio2.git
- **Rama principal de desarrollo:** desarrollo

### Distribución del trabajo:
| Integrante | Rama | Aporte |
|------------|------|--------|
| Juan Diego Perez Perez | models-schemas | Configuración db, modelos SQLAlchemy y schemas Pydantic |
| Valentina Zapata Alvarez | desarrollo | Funciones CRUD y endpoints API |

  ### Merge realizado:
Se utilizo La rama `models-schemas` fue fusionada con la rama `desarrollo`, donde se encuentra el proyecto completo y funcional.

## 9. Conclusiones
- Se logró implementar un servicio web funcional con persistencia en PostgreSQL
- La arquitectura por capas facilita el mantenimiento y escalabilidad del código
- El uso de SQLAlchemy simplifica las operaciones con la base de datos
- Git y GitHub permitieron trabajar de forma colaborativa y organizada
- El manejo de ramas permitió que cada integrante trabajara de forma independiente sin afectar el trabajo del otro

