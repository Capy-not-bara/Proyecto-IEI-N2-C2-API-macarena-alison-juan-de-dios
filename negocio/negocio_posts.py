"""Operaciones de negocio para el recurso posts de JSONPlaceholder."""

from prettytable import PrettyTable

from auxiliares.urls import posts_url
from negocio.cliente_http import leer_json_lista, leer_json_objeto, solicitar_api


def _respuesta_exitosa(respuesta):
    """Indica si el código HTTP corresponde a una respuesta exitosa."""
    return 200 <= respuesta.status_code < 300


def get_posts(tabla:PrettyTable):
    """Carga las publicaciones en la tabla recibida y la devuelve."""
    respuesta = solicitar_api('GET', posts_url)
    if respuesta is None:
        return tabla

    if _respuesta_exitosa(respuesta) and respuesta.content:
        publicaciones = leer_json_lista(respuesta, 'obtener las publicaciones')
        if publicaciones is None:
            return tabla

        tabla.field_names = ['Id','Id Usuario','Título','Contenido']
        tabla.max_width = {
            'Id':10,
            'Id Usuario':10,
            'Título':30,
            'Contenido':100
        }
        
        for post in publicaciones:
            tabla.add_row([
                post.get('id', ''),
                post.get('userId', ''),
                post.get('title', ''),
                post.get('body', ''),
            ])
    elif _respuesta_exitosa(respuesta):
        print('La API no devolvió publicaciones.')
    else:
        print('No se pudieron obtener las publicaciones.')

    return tabla


def get_post_by_id(id_post):
    """Obtiene y devuelve una publicación por su ID."""
    respuesta = solicitar_api('GET', f'{posts_url}/{id_post}')
    if respuesta is None:
        return None

    if _respuesta_exitosa(respuesta) and respuesta.content:
        return leer_json_objeto(respuesta, 'obtener la publicación')
    if _respuesta_exitosa(respuesta):
        print(f'La API no devolvió la publicación {id_post}.')
    else:
        print(f'No se pudo obtener la publicación {id_post}.')

    return None


def post_posts(id_usuario, title, body):
    """Crea una publicación asociada al usuario indicado."""
    post = {
        'userId': id_usuario,
        'title':title,
        'body':body
    }
    respuesta = solicitar_api('POST', posts_url, json=post)
    if respuesta is None:
        return

    if _respuesta_exitosa(respuesta):
        print('Publicación creada con éxito:')
        if respuesta.content:
            datos = leer_json_objeto(respuesta, 'crear la publicación')
            if datos is not None:
                print(f'Info de la publicación: {datos}')
    else:
        print('No se pudo crear la publicación.')

def update_post(id_post, id_usuario, title, body):
    """Actualiza los datos de una publicación existente."""
    post = {
        'userId': id_usuario,
        'title':title,
        'body':body
    }
    respuesta = solicitar_api('PUT', f'{posts_url}/{id_post}', json=post)
    if respuesta is None:
        return

    if _respuesta_exitosa(respuesta):
        print('Publicación actualizada con éxito:')
        if respuesta.content:
            datos = leer_json_objeto(respuesta, 'actualizar la publicación')
            if datos is not None:
                print(f'Info de la publicación: {datos}')
    else:
        print('No se pudo actualizar la publicación.')

def delete_post(id_post):
    """Elimina la publicación indicada por su ID."""
    respuesta = solicitar_api('DELETE', f'{posts_url}/{id_post}')
    if respuesta is None:
        return

    if _respuesta_exitosa(respuesta):
        print(f'Publicación {id_post} eliminada con éxito.')
    else:
        print('No se pudo eliminar la publicación.')

