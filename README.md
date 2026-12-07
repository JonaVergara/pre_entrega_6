# 📝 BLOG

> Este MENU de blog tiene una serie de opciones para poder validar y hacer distintas operaciones con respecto a los posts del blog

---

## Como se ejecuta el programa ?

** Desde la carpeta Raiz ejecuta:

python main.py

---

## 🚀 Funcionalidades Principales

Aquí puedes detallar las funciones de tu sistema ordenadas por módulos o características:

*   ** Listado de Posts:** Permite visualizar todos los artículos disponibles en el sistema con su respectivo ID, título y estado[cite: 2].
*   ** Búsqueda por Título:** Filtra los posts de forma interactiva ingresando palabras clave del título[cite: 1].
*   ** Filtrado por Etiquetas (Tags):** Permite buscar posts asociados a una etiqueta específica (con validación de mayúsculas/minúsculas)[cite: 1].
*   ** Validación y Revisión de Posts:** Permite seleccionar un post por su ID para validar que cumpla con los requisitos estructurales y de contenido, arrojando alertas o errores en caso de haberlos[cite: 2].
*   ** Gestión Modular:** El código está estructurado en módulos independientes para separar la lógica de negocio, menús, datos y validaciones.
*   ** Cargar posts**Permite cargar nuevos posts al JSON.

---

## Estructura del Proyecto

## Estructura del Proyecto

El proyecto está organizado de la siguiente manera:

```text
pre_entrega_6/
│
├── blog/                      # Paquete principal del blog
│   ├── __init__.py
│   ├── datos.py               # Lectura, escritura y gestión de datos
│   ├── menu.py                # Menú principal
│   ├── modelos.py             # Estructuras y modelos, tiene metodos para filtrar,buscar,cargar
│   ├── operaciones.py         # Se encarga de pedir datos para busqueda
│   └── validaciones.py        # Funciones para revisar y validar los posts
│
├── main.py                    # Archivo principal para ejecutar la aplicación
├── posts.json                 # Almacenamiento persistente de los posts en formato JSON
└── README.md                  # Documentación del proyecto

