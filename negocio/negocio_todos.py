"""Operaciones de negocio para el recurso todos de JSONPlaceholder."""

from prettytable import PrettyTable

from auxiliares.urls import todos_url
from negocio.cliente_http import leer_json_lista, leer_json_objeto, solicitar_api


def _respuesta_exitosa(respuesta):
    """Indica si el código HTTP corresponde a una respuesta exitosa."""
    return 200 <= respuesta.status_code < 300


def get_todos(tabla: PrettyTable):
    """Carga todas las tareas en la tabla recibida y la devuelve."""
    respuesta = solicitar_api('GET', todos_url)
    if respuesta is None:
        return tabla

    if _respuesta_exitosa(respuesta) and respuesta.content:
        tareas = leer_json_lista(respuesta, 'obtener las tareas')
        if tareas is None:
            return tabla

        tabla.field_names = ['Id', 'Id Usuario', 'Título', 'Completada']
        tabla.max_width = {
            'Id': 10,
            'Id Usuario': 10,
            'Título': 100,
            'Completada': 12,
        }

        for todo in tareas:
            tabla.add_row([
                todo.get('id', ''),
                todo.get('userId', ''),
                todo.get('title', ''),
                todo.get('completed', ''),
            ])
    elif _respuesta_exitosa(respuesta):
        print('La API no devolvió tareas.')
    else:
        print('No se pudieron obtener las tareas.')

    return tabla


def get_todo_by_id(id_todo):
    """Obtiene y devuelve una tarea por su ID."""
    respuesta = solicitar_api('GET', f'{todos_url}/{id_todo}')
    if respuesta is None:
        return None

    if _respuesta_exitosa(respuesta) and respuesta.content:
        return leer_json_objeto(respuesta, 'obtener la tarea')
    if _respuesta_exitosa(respuesta):
        print(f'La API no devolvió la tarea {id_todo}.')
    else:
        print(f'No se pudo obtener la tarea {id_todo}.')

    return None


def post_todos(id_usuario, title, completed):
    """Crea una tarea asociada al usuario indicado."""
    todo = {
        'userId': id_usuario,
        'title': title,
        'completed': completed,
    }
    respuesta = solicitar_api('POST', todos_url, json=todo)
    if respuesta is None:
        return

    if _respuesta_exitosa(respuesta):
        print('Tarea creada con éxito:')
        if respuesta.content:
            datos = leer_json_objeto(respuesta, 'crear la tarea')
            if datos is not None:
                print(f'Info de la tarea: {datos}')
    else:
        print('No se pudo crear la tarea.')


def update_todo(id_todo, id_usuario, title, completed):
    """Actualiza los datos de una tarea existente."""
    todo = {
        'userId': id_usuario,
        'title': title,
        'completed': completed,
    }
    respuesta = solicitar_api('PUT', f'{todos_url}/{id_todo}', json=todo)
    if respuesta is None:
        return

    if _respuesta_exitosa(respuesta):
        print('Tarea actualizada con éxito:')
        if respuesta.content:
            datos = leer_json_objeto(respuesta, 'actualizar la tarea')
            if datos is not None:
                print(f'Info de la tarea: {datos}')
    else:
        print('No se pudo actualizar la tarea.')


def delete_todo(id_todo):
    """Elimina la tarea indicada."""
    respuesta = solicitar_api('DELETE', f'{todos_url}/{id_todo}')
    if respuesta is None:
        return

    if _respuesta_exitosa(respuesta):
        print(f'Tarea {id_todo} eliminada con éxito.')
    else:
        print('No se pudo eliminar la tarea.')
