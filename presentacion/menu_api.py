"""Menús para seleccionar grupos de datos y operaciones de JSONPlaceholder."""

import re

from auxiliares import grupos
from presentacion.presentacion_posts import (
    obtener_posts,
    obtener_post_por_id,
    crear_post,
    actualizar_post,
    eliminar_post
)
from presentacion.presentacion_users import (
    obtener_users,
    obtener_user_por_id,
    crear_user,
    actualizar_user,
    eliminar_user,
)
from presentacion.presentacion_albums import (
    obtener_albums,
    obtener_album_por_id,
    crear_album,
    actualizar_album,
    eliminar_album,
)
from presentacion.presentacion_photos import (
    obtener_photos,
    obtener_photo_por_id,
    crear_photo,
    actualizar_photo,
    eliminar_photo,
)
from presentacion.presentacion_todos import (
    obtener_todos,
    obtener_todo_por_id,
    crear_todo,
    actualizar_todo,
    eliminar_todo,
)
from presentacion.presentacion_comments import (
    obtener_comments,
    obtener_comment_por_id,
    crear_comment,
    actualizar_comment,
    eliminar_comment,
)


def menu_posts():
    """Solicita y ejecuta una operación GET o CRUD para el grupo posts."""
    acciones = {
        "1": ("traer post (todas)", obtener_posts),
        "2": ("traer post por ID", obtener_post_por_id),
        "3": ("crear post", crear_post),
        "4": ("actualizar post", actualizar_post),
        "5": ("borrar post", eliminar_post),
    }

    while True:
        print("\n=== Operaciones de posts ===")
        for opcion, (metodo, _) in acciones.items():
            print(f"{opcion}. {metodo}")
        print("6. Volver al menú principal")

        seleccion = input("Seleccione una operación [1-6]: ").strip()
        if not re.fullmatch(r'[1-6]', seleccion):
            print("Opción no válida. Intente nuevamente.")
            continue
        if seleccion == "6":
            return
        if seleccion in acciones:
            acciones[seleccion][1]()


def menu_users():
    """Solicita y ejecuta una operación GET o CRUD para el grupo users."""
    acciones = {
        "1": ("traer usuarios (todos)", obtener_users),
        "2": ("traer usuario por ID", obtener_user_por_id),
        "3": ("crear usuario", crear_user),
        "4": ("actualizar usuario", actualizar_user),
        "5": ("borrar usuario", eliminar_user),
    }

    while True:
        print("\n=== Operaciones de users ===")
        for opcion, (metodo, _) in acciones.items():
            print(f"{opcion}. {metodo}")
        print("6. Volver al menú principal")

        seleccion = input("Seleccione una operación [1-6]: ").strip()
        if not re.fullmatch(r'[1-6]', seleccion):
            print("Opción no válida. Intente nuevamente.")
            continue
        if seleccion == "6":
            return
        if seleccion in acciones:
            acciones[seleccion][1]()


def _menu_recurso(nombre, acciones):
    """Solicita y ejecuta operaciones CRUD para el recurso indicado."""
    while True:
        print(f"\n=== Operaciones de {nombre} ===")
        for opcion, (metodo, _) in acciones.items():
            print(f"{opcion}. {metodo}")
        print("6. Volver al menú principal")

        seleccion = input("Seleccione una operación [1-6]: ").strip()
        if not re.fullmatch(r'[1-6]', seleccion):
            print("Opción no válida. Intente nuevamente.")
            continue
        if seleccion == "6":
            return
        if seleccion in acciones:
            acciones[seleccion][1]()


def menu_albums():
    """Solicita y ejecuta operaciones CRUD para el grupo albums."""
    _menu_recurso("albums", {
        "1": ("traer álbumes (todos)", obtener_albums),
        "2": ("traer álbum por ID", obtener_album_por_id),
        "3": ("crear álbum", crear_album),
        "4": ("actualizar álbum", actualizar_album),
        "5": ("borrar álbum", eliminar_album),
    })


def menu_photos():
    """Solicita y ejecuta operaciones CRUD para el grupo photos."""
    _menu_recurso("photos", {
        "1": ("traer fotos (todas)", obtener_photos),
        "2": ("traer foto por ID", obtener_photo_por_id),
        "3": ("crear foto", crear_photo),
        "4": ("actualizar foto", actualizar_photo),
        "5": ("borrar foto", eliminar_photo),
    })


def menu_todos():
    """Solicita y ejecuta operaciones CRUD para el grupo todos."""
    _menu_recurso("todos", {
        "1": ("traer tareas (todas)", obtener_todos),
        "2": ("traer tarea por ID", obtener_todo_por_id),
        "3": ("crear tarea", crear_todo),
        "4": ("actualizar tarea", actualizar_todo),
        "5": ("borrar tarea", eliminar_todo),
    })


def menu_comments():
    """Solicita y ejecuta operaciones CRUD para el grupo comments."""
    _menu_recurso("comments", {
        "1": ("traer comentarios (todos)", obtener_comments),
        "2": ("traer comentario por ID", obtener_comment_por_id),
        "3": ("crear comentario", crear_comment),
        "4": ("actualizar comentario", actualizar_comment),
        "5": ("borrar comentario", eliminar_comment),
    })


def menu_principal():
    """Solicita y devuelve un grupo de datos de JSONPlaceholder."""
    while True:
        print("\n=== Menú principal ===")
        for opcion, grupo in grupos.items():
            print(f"{opcion}. {grupo}")
        print("7. Cerrar programa")

        seleccion = input("Seleccione una opción [1-7]: ").strip()
        if not re.fullmatch(r'[1-7]', seleccion):
            print("Opción no válida. Intente nuevamente.")
            continue
        if seleccion == "7":
            print("Saliendo del programa.")
            return
        if seleccion in grupos:
            grupo = grupos[seleccion]
            print(f"Grupo seleccionado: {grupo}")
            if grupo == "posts":
                menu_posts()
                continue
            if grupo == "users":
                menu_users()
                continue
            if grupo == "albums":
                menu_albums()
                continue
            if grupo == "photos":
                menu_photos()
                continue
            if grupo == "todos":
                menu_todos()
                continue
            if grupo == "comments":
                menu_comments()
                continue
            else:
                print(
                    f"Las operaciones para '{grupo}' deben ser implementadas "
                    "por los estudiantes."
                )
            return grupo

        print("Opción no válida. Intente nuevamente.")