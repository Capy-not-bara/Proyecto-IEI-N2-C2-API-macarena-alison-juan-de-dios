# Proyecto: API JSONPlaceholder

Este proyecto consume [JSONPlaceholder](https://jsonplaceholder.typicode.com), una API pública de prueba. Permite practicar solicitudes HTTP con distintos grupos de datos.

> **Estado del proyecto:** la aplicación implementa operaciones CRUD para `posts`, `comments`, `albums`, `photos`, `todos` y `users`. `posts` se utiliza como referencia de clase para los demás recursos.

---

## Ejecutar la aplicación

Se requiere Python y las dependencias `requests` y `prettytable`. Si no están instaladas en el intérprete seleccionado, instalar con:

```bash
python -m pip install requests prettytable
```

Iniciar la aplicación desde la carpeta del proyecto:

```bash
python main.py
```

El menú principal permite seleccionar uno de estos grupos:

1. `posts`
2. `comments`
3. `albums`
4. `photos`
5. `todos`
6. `users`

Cada grupo cuenta con un submenú para consultar todos los registros, consultar por ID, crear, actualizar y eliminar. La opción 6 permite regresar al menú principal.

<div style="page-break-after: always;"></div>

---

## Ejemplo implementado: `posts`

Al seleccionar `posts`, se muestran las operaciones:

| Opción | Método HTTP | Operación |
| --- | --- | --- |
| 1 | GET | Consulta y muestra todas las publicaciones. |
| 2 | GET | Solicita un ID entre 1 y 100 y muestra esa publicación. |
| 3 | POST | Solicita los datos y crea una publicación de prueba. |
| 4 | PUT | Solicita los datos y actualiza una publicación de prueba. El ID ingresado debe estar entre 1 y 100. |
| 5 | DELETE | Solicita el ID y elimina una publicación de prueba. |
| 6 | — | Sale del submenú. |

El código de referencia está organizado así:

| Archivo | Responsabilidad |
| --- | --- |
| `auxiliares/urls.py` | Define las URLs de los recursos de la API. |
| `auxiliares/menus.py` | Define las opciones numéricas del menú principal. |
| `presentacion/menu_api.py` | Muestra el menú principal y los submenús CRUD de los recursos. |
| `presentacion/presentacion_posts.py` | Solicita datos al usuario y presenta los resultados. |
| `negocio/negocio_posts.py` | Envía las solicitudes HTTP y procesa sus respuestas. |
| `main.py` | Inicia la aplicación. |
