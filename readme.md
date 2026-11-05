EcoRutas Chile - Sistema de Gestión de Ecoturismo y Aventura

Proyecto desarrollado para la Presente Evaluación Sumativa, implementando una aplicación web completa en Django para la agencia de ecoturismo **EcoRutas Chile**.

Tecnologías Utilizadas
Python 3.14+
Django 6.1.2
Bootstrap 5
SQLite (Base de datos relacional)
python-dotenv (Para gestión segura de variables de entorno)



Módulos Implementados

Módulo 1: Configuración, Entorno y Capa de Datos
Configuración de entorno virtual, dependencias en `requirements.txt` y variables de entorno (`.env`).
Modelos relacionales con integridad referencial (`RegionTuristica` y `TourExpedicion` con `ForeignKey(on_delete=models.PROTECT)`).
Validadores personalizados (`MinValueValidator`), campos numéricos con restricciones y baja lógica (`activo`).
Comando personalizado de población masiva: `python manage.py poblar_datos`.

Módulo 2: Panel de Administración Personalizado
Personalización de cabeceras corporativas (`site_header`, `site_title`, `index_title`).
Configuración avanzada en `admin.py` con `list_display`, filtros laterales, buscador y campos editables en lista.

Módulo 3: Operaciones CRUD Completas en el Frontend
Catálogo público con diseño en tarjetas Bootstrap 5.
Buscador simultáneo con objetos `Q` (filtrado por título, código o descripción) y selector por región.
Paginación implementada con la clase `Paginator` de Django.
Vistas web completas para Crear (`ModelForm` con subida de imágenes y `clean_`), Actualizar y Dar de baja (baja lógica).

Módulo 4: Sesiones HTTP, Seguridad y Canasta de Viaje
Sistema de canasta/itinerario transitorio basado en la sesión del usuario (`request.session`).
Cálculo automático de subtotales por tour y total general.
Contador dinámico de ítems integrado en la barra de navegación (`base.html`).



Bitácora de Apoyo con Inteligencia Artificial (Prompts Técnicos)

Como parte de los requerimientos metodológicos, se documentan los 3 prompts técnicos principales utilizados durante el desarrollo asistido:

1. Prompt 1 (Modelos y Capa de Datos):
"Necesito diseñar los modelos relacionales para EcoRutas Chile en Django, con RegionTuristica y TourExpedicion, aplicando baja lógica, validaciones de montos positivos y el comando personalizado para poblar la base de datos."
Resultado: Estructura de modelos robusta con restricciones a nivel de base de datos y comando de población funcional.

2. Prompt 2 (Buscador Q y Paginación):
"¿Cómo puedo implementar un buscador avanzado usando objetos Q en Django que busque simultáneamente en el título, código y descripción de los tours, combinándolo con un paginador de Bootstrap?"
Resultado: Lógica de filtrado limpia en `views.py` y paginador integrado correctamente en el template del catálogo.

3. Prompt 3 (Gestión de Carrito en Sesión):
"Ayúdame a estructurar las vistas en Django para agregar, ver y eliminar productos de la canasta de viajes utilizando únicamente `request.session`, calculando subtotales y mostrando un contador en el navbar."
Resultado: Implementación segura de carrito transitorio sin necesidad de persistencia en base de datos para usuarios invitados.


