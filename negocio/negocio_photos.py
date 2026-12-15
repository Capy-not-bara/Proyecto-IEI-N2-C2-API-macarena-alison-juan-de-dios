"""Operaciones de negocio para el recurso photos de JSONPlaceholder."""

from prettytable import PrettyTable

from auxiliares.urls import photos_url
from negocio.cliente_http import leer_json_lista, leer_json_objeto, solicitar_api


def _respuesta_exitosa(respuesta):
    """Indica si el código HTTP corresponde a una respuesta exitosa."""
    return 200 <= respuesta.status_code < 300


def get_photos(tabla: PrettyTable):
    """Carga todas las fotos en la tabla recibida y la devuelve."""
    respuesta = solicitar_api('GET', photos_url)
    if respuesta is None:
        return tabla

    if _respuesta_exitosa(respuesta) and respuesta.content:
        fotos = leer_json_lista(respuesta, 'obtener las fotos')
        if fotos is None:
            return tabla

        tabla.field_names = [
            'Id',
            'Id Álbum',
            'Título',
            'URL',
            'URL Miniatura',
        ]
        tabla.max_width = {
            'Id': 10,
            'Id Álbum': 10,
            'Título': 60,
            'URL': 60,
            'URL Miniatura': 60,
        }

        for photo in fotos:
            tabla.add_row([
                photo.get('id', ''),
                photo.get('albumId', ''),
                photo.get('title', ''),
                photo.get('url', ''),
                photo.get('thumbnailUrl', ''),
            ])
    elif _respuesta_exitosa(respuesta):
        print('La API no devolvió fotos.')
    else:
        print('No se pudieron obtener las fotos.')

    return tabla


def get_photo_by_id(id_photo):
    """Obtiene y devuelve una foto por su ID."""
    respuesta = solicitar_api('GET', f'{photos_url}/{id_photo}')
    if respuesta is None:
        return None

    if _respuesta_exitosa(respuesta) and respuesta.content:
        return leer_json_objeto(respuesta, 'obtener la foto')
    if _respuesta_exitosa(respuesta):
        print(f'La API no devolvió la foto {id_photo}.')
    else:
        print(f'No se pudo obtener la foto {id_photo}.')

    return None


def post_photos(id_album, title, url, thumbnail_url):
    """Crea una foto asociada al álbum indicado."""
    photo = {
        'albumId': id_album,
        'title': title,
        'url': url,
        'thumbnailUrl': thumbnail_url,
    }
    respuesta = solicitar_api('POST', photos_url, json=photo)
    if respuesta is None:
        return

    if _respuesta_exitosa(respuesta):
        print('Foto creada con éxito:')
        if respuesta.content:
            datos = leer_json_objeto(respuesta, 'crear la foto')
            if datos is not None:
                print(f'Info de la foto: {datos}')
    else:
        print('No se pudo crear la foto.')


def update_photo(id_photo, id_album, title, url, thumbnail_url):
    """Actualiza los datos de una foto existente."""
    photo = {
        'albumId': id_album,
        'title': title,
        'url': url,
        'thumbnailUrl': thumbnail_url,
    }
    respuesta = solicitar_api('PUT', f'{photos_url}/{id_photo}', json=photo)
    if respuesta is None:
        return

    if _respuesta_exitosa(respuesta):
        print('Foto actualizada con éxito:')
        if respuesta.content:
            datos = leer_json_objeto(respuesta, 'actualizar la foto')
            if datos is not None:
                print(f'Info de la foto: {datos}')
    else:
        print('No se pudo actualizar la foto.')


def delete_photo(id_photo):
    """Elimina la foto indicada."""
    respuesta = solicitar_api('DELETE', f'{photos_url}/{id_photo}')
    if respuesta is None:
        return

    if _respuesta_exitosa(respuesta):
        print(f'Foto {id_photo} eliminada con éxito.')
    else:
        print('No se pudo eliminar la foto.')
