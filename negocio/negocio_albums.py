"""Operaciones de negocio para el recurso albums de JSONPlaceholder."""

from prettytable import PrettyTable

from auxiliares.urls import albums_url
from negocio.cliente_http import leer_json_lista, leer_json_objeto, solicitar_api


def _respuesta_exitosa(respuesta):
    """Indica si el código HTTP corresponde a una respuesta exitosa."""
    return 200 <= respuesta.status_code < 300


def get_albums(tabla: PrettyTable):
    """Carga todos los álbumes en la tabla recibida y la devuelve."""
    respuesta = solicitar_api('GET', albums_url)
    if respuesta is None:
        return tabla

    if _respuesta_exitosa(respuesta) and respuesta.content:
        albumes = leer_json_lista(respuesta, 'obtener los álbumes')
        if albumes is None:
            return tabla

        tabla.field_names = ['Id', 'Id Usuario', 'Título']
        tabla.max_width = {
            'Id': 10,
            'Id Usuario': 10,
            'Título': 100,
        }

        for album in albumes:
            tabla.add_row([
                album.get('id', ''),
                album.get('userId', ''),
                album.get('title', ''),
            ])
    elif _respuesta_exitosa(respuesta):
        print('La API no devolvió álbumes.')
    else:
        print('No se pudieron obtener los álbumes.')

    return tabla


def get_album_by_id(id_album):
    """Obtiene y devuelve un álbum por su ID."""
    respuesta = solicitar_api('GET', f'{albums_url}/{id_album}')
    if respuesta is None:
        return None

    if _respuesta_exitosa(respuesta) and respuesta.content:
        return leer_json_objeto(respuesta, 'obtener el álbum')
    if _respuesta_exitosa(respuesta):
        print(f'La API no devolvió el álbum {id_album}.')
    else:
        print(f'No se pudo obtener el álbum {id_album}.')

    return None


def post_albums(id_usuario, title):
    """Crea un álbum asociado al usuario indicado."""
    album = {
        'userId': id_usuario,
        'title': title,
    }
    respuesta = solicitar_api('POST', albums_url, json=album)
    if respuesta is None:
        return

    if _respuesta_exitosa(respuesta):
        print('Álbum creado con éxito:')
        if respuesta.content:
            datos = leer_json_objeto(respuesta, 'crear el álbum')
            if datos is not None:
                print(f'Info del álbum: {datos}')
    else:
        print('No se pudo crear el álbum.')


def update_album(id_album, id_usuario, title):
    """Actualiza los datos de un álbum existente."""
    album = {
        'userId': id_usuario,
        'title': title,
    }
    respuesta = solicitar_api('PUT', f'{albums_url}/{id_album}', json=album)
    if respuesta is None:
        return

    if _respuesta_exitosa(respuesta):
        print('Álbum actualizado con éxito:')
        if respuesta.content:
            datos = leer_json_objeto(respuesta, 'actualizar el álbum')
            if datos is not None:
                print(f'Info del álbum: {datos}')
    else:
        print('No se pudo actualizar el álbum.')


def delete_album(id_album):
    """Elimina el álbum indicado."""
    respuesta = solicitar_api('DELETE', f'{albums_url}/{id_album}')
    if respuesta is None:
        return

    if _respuesta_exitosa(respuesta):
        print(f'Álbum {id_album} eliminado con éxito.')
    else:
        print('No se pudo eliminar el álbum.')
