# Instructivo EcoRutas Chile

## Qué es el proyecto

Aplicación web desarrollada con Django y Django REST Framework para gestionar regiones turísticas y expediciones de ecoturismo.

Incluye:

- Catálogo web de expediciones.
- Buscador y filtro por región.
- Detalle de cada tour.
- Creación, edición y baja lógica de tours.
- Canasta de viaje basada en sesión.
- Panel de administración personalizado.
- API REST con autenticación JWT.
- Frontend de consumo de la API en `/api-frontend/`.

## Inicio rápido

```powershell
.\.venv\Scripts\activate
python manage.py migrate
python manage.py poblar_datos
python manage.py runserver
```

Abrir en el navegador:

```text
http://127.0.0.1:8000/
```

Para ejecutar las pruebas:

```powershell
python manage.py test
```

## Usuarios de prueba

| Usuario | Contraseña | Permisos |
| --- | --- | --- |
| `admin` | `admin123` | Superusuario y CRUD completo en la API |
| `operador` | `op123456` | Solo lectura en la API |

Los usuarios se administran desde:

```text
http://127.0.0.1:8000/admin/
```

## Dónde está cada cosa

| Elemento | Archivo o ruta | Función |
| --- | --- | --- |
| Base de datos | `db.sqlite3` | Guarda regiones, tours, usuarios y sesiones |
| Configuración de la base de datos | `core/settings.py` | Define SQLite y el archivo `db.sqlite3` |
| Modelos | `app_datos/models.py` | Define `RegionTuristica` y `TourExpedicion` |
| Migración inicial | `app_datos/migrations/0001_initial.py` | Crea las tablas a partir de los modelos |
| Formularios | `app_datos/forms.py` | Valida los datos de los tours |
| Vistas web y API | `app_datos/views.py` | Catálogo, carrito, CRUD y viewsets |
| Serializadores | `app_datos/serializers.py` | Convierten los modelos a JSON |
| Rutas de la API | `app_datos/api_urls.py` | Define los endpoints y las rutas JWT |
| Rutas generales | `core/urls.py` | Conecta admin, API y sitio web |
| Panel de administración | `app_datos/admin.py` | Personaliza el admin de Django |
| Datos iniciales | `app_datos/management/commands/poblar_datos.py` | Crea regiones, tours, usuarios y grupo |
| Plantillas | `templates/app_datos/` | Catálogo, carrito, login, detalle y frontend API |
| Formato de precios | `app_datos/templatetags/clp.py` | Muestra montos como `$45.000` |
| Pruebas | `app_datos/tests.py` | Pruebas de web, API, JWT y permisos |

## Cómo se crea la base de datos

1. Los modelos se definen en `app_datos/models.py`.
2. `makemigrations` genera el archivo de migración.
3. `migrate` aplica la migración y crea las tablas en `db.sqlite3`.
4. `poblar_datos` carga los datos iniciales.

Comandos:

```powershell
python manage.py makemigrations
python manage.py migrate
python manage.py poblar_datos
```

`db.sqlite3`, `.env` y `media/` están excluidos de Git mediante `.gitignore`.

## Rutas principales

| Ruta | Función |
| --- | --- |
| `/` | Catálogo de expediciones |
| `/tour/<id>/` | Detalle de una expedición |
| `/login/` | Inicio de sesión web |
| `/tour/nuevo/` | Crear expedición |
| `/tour/<id>/editar/` | Editar expedición |
| `/tour/<id>/eliminar/` | Dar de baja una expedición |
| `/carrito/` | Ver canasta |
| `/carrito/agregar/<id>/` | Agregar tour a la canasta |
| `/carrito/eliminar/<id>/` | Quitar tour de la canasta |
| `/admin/` | Panel de administración |
| `/api-frontend/` | Frontend que consume la API |
| `/api/` | API navegable |
| `/api-auth/login/` | Login para la API navegable |

## API REST

La API permite trabajar con regiones y expediciones en formato JSON.

### Endpoints principales

| Método | Endpoint | Acción |
| --- | --- | --- |
| POST | `/api/token/` | Obtener token JWT |
| POST | `/api/token/refresh/` | Renovar token |
| GET | `/api/tours/` | Listar expediciones |
| POST | `/api/tours/` | Crear expedición |
| GET | `/api/tours/<id>/` | Ver una expedición |
| PUT / PATCH | `/api/tours/<id>/` | Actualizar expedición |
| DELETE | `/api/tours/<id>/` | Eliminar expedición |
| GET | `/api/regiones/` | Listar regiones |
| POST | `/api/regiones/` | Crear región |
| GET | `/api/regiones/<id>/` | Ver una región |
| PUT / PATCH | `/api/regiones/<id>/` | Actualizar región |
| DELETE | `/api/regiones/<id>/` | Eliminar región |

### Autenticación

Primero se obtiene el token:

```bash
curl -X POST http://127.0.0.1:8000/api/token/ \
-H "Content-Type: application/json" \
-d "{\"username\":\"admin\",\"password\":\"admin123\"}"
```

Luego se envía el token en cada solicitud:

```text
Authorization: Bearer ACCESS_TOKEN
```

### Permisos

- Sin token: la API responde `401`.
- `admin`: puede consultar, crear, actualizar y eliminar.
- `operador`: puede consultar, pero recibe `403` al intentar escribir.

### Eliminación de regiones

Una región con expediciones asociadas no se puede eliminar porque la relación usa `on_delete=models.PROTECT`.

La API responde `409 Conflict` con el mensaje:

```json
{
  "detail": "No se puede eliminar la región porque tiene expediciones asociadas."
}
```

Para eliminarla, primero se debe eliminar o reasignar la expedición.

## Cómo funciona `/api-frontend/`

La página `/api-frontend/` permite demostrar el consumo real de la API:

1. Se ingresa con usuario y contraseña.
2. Se obtiene un token JWT.
3. Se cargan las regiones con `GET`.
4. Se cargan las expediciones con `GET`.
5. Se crean expediciones con `POST`.
6. Se editan con `PUT`.
7. Se eliminan con `DELETE`.
8. Se muestra el estado de la sesión y los errores de permisos.

## Guion para la exposición

### 1. Presentación

> “EcoRutas Chile es un sistema web Django para administrar expediciones de ecoturismo. Integra sitio web, panel administrativo, base de datos, sesiones y una API REST con JWT.”

### 2. Capa de datos

Mostrar `app_datos/models.py` y explicar:

- Una región tiene muchas expediciones.
- La relación usa `PROTECT` para cuidar la integridad referencial.
- Los tours usan baja lógica mediante el campo `activo`.
- La base de datos es SQLite y se encuentra en `db.sqlite3`.

### 3. Sitio web

Mostrar:

```text
/
/carrito/
/admin/
```

Explicar:

- Catálogo con buscador y paginación.
- Formularios de creación y edición.
- Canasta en sesión con subtotales y total general.
- Panel de administración en español.

### 4. API REST

Explicar:

- La API entrega y recibe datos en JSON.
- Usa serializadores para validar la información.
- Usa JWT para autenticar usuarios.
- `admin` tiene CRUD completo.
- `operador` solo puede leer.

### 5. Demo en vivo

1. Abrir `/` y mostrar el catálogo.
2. Buscar y filtrar una expedición.
3. Iniciar sesión con `admin`.
4. Agregar un tour a la canasta.
5. Abrir `/carrito/` y mostrar el total.
6. Entrar a `/admin/`.
7. Abrir `/api-frontend/`.
8. Iniciar sesión y mostrar GET, POST, PUT y DELETE.
9. Cerrar sesión e ingresar como `operador`.
10. Intentar una acción de escritura y mostrar el `403`.

### 6. Cierre

> “El proyecto integra todos los componentes: modelos relacionales, migraciones, panel administrativo, operaciones CRUD, manejo de sesiones, API REST segura con JWT y un frontend que demuestra su consumo.”
