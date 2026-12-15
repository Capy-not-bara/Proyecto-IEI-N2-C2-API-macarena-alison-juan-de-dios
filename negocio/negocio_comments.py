"""Operaciones de negocio para el recurso comments de JSONPlaceholder."""

from prettytable import PrettyTable

from auxiliares.urls import comments_url
from negocio.cliente_http import leer_json_lista, leer_json_objeto, solicitar_api


def _respuesta_exitosa(respuesta):
    """Indica si el código HTTP corresponde a una respuesta exitosa."""
    return 200 <= respuesta.status_code < 300


def get_comments(tabla: PrettyTable):
    """Carga todos los comentarios en la tabla recibida y la devuelve."""
    respuesta = solicitar_api('GET', comments_url)
    if respuesta is None:
        return tabla

    if _respuesta_exitosa(respuesta) and respuesta.content:
        comentarios = leer_json_lista(respuesta, 'obtener los comentarios')
        if comentarios is None:
            return tabla

        tabla.field_names = ['Id', 'Id Publicación', 'Nombre', 'Email', 'Contenido']
        tabla.max_width = {
            'Id': 10,
            'Id Publicación': 15,
            'Nombre': 30,
            'Email': 30,
            'Contenido': 100,
        }

        for comment in comentarios:
            tabla.add_row([
                comment.get('id', ''),
                comment.get('postId', ''),
                comment.get('name', ''),
                comment.get('email', ''),
                comment.get('body', ''),
            ])
    elif _respuesta_exitosa(respuesta):
        print('La API no devolvió comentarios.')
    else:
        print('No se pudieron obtener los comentarios.')

    return tabla


def get_comment_by_id(id_comment):
    """Obtiene y devuelve un comentario por su ID."""
    respuesta = solicitar_api('GET', f'{comments_url}/{id_comment}')
    if respuesta is None:
        return None

    if _respuesta_exitosa(respuesta) and respuesta.content:
        return leer_json_objeto(respuesta, 'obtener el comentario')
    if _respuesta_exitosa(respuesta):
        print(f'La API no devolvió el comentario {id_comment}.')
    else:
        print(f'No se pudo obtener el comentario {id_comment}.')

    return None


def post_comments(id_post, name, email, body):
    """Crea un comentario asociado a una publicación."""
    if isinstance(id_post, dict):
        comment = dict(id_post)
    else:
        comment = {
            'postId': id_post,
            'name': name,
            'email': email,
            'body': body,
        }
    respuesta = solicitar_api('POST', comments_url, json=comment)
    if respuesta is None:
        return

    if _respuesta_exitosa(respuesta):
        print('Comentario creado con éxito:')
        if respuesta.content:
            datos = leer_json_objeto(respuesta, 'crear el comentario')
            if datos is not None:
                print(f'Info del comentario: {datos}')
    else:
        print('No se pudo crear el comentario.')


def update_comment(id_comment, id_post, name, email, body):
    """Actualiza los datos de un comentario existente."""
    if isinstance(id_post, dict):
        comment = dict(id_post)
    else:
        comment = {
            'postId': id_post,
            'name': name,
            'email': email,
            'body': body,
        }
    respuesta = solicitar_api('PUT', f'{comments_url}/{id_comment}', json=comment)
    if respuesta is None:
        return

    if _respuesta_exitosa(respuesta):
        print('Comentario actualizado con éxito:')
        if respuesta.content:
            datos = leer_json_objeto(respuesta, 'actualizar el comentario')
            if datos is not None:
                print(f'Info del comentario: {datos}')
    else:
        print('No se pudo actualizar el comentario.')


def delete_comment(id_comment):
    """Elimina el comentario indicado."""
    respuesta = solicitar_api('DELETE', f'{comments_url}/{id_comment}')
    if respuesta is None:
        return

    if _respuesta_exitosa(respuesta):
        print(f'Comentario {id_comment} eliminado con éxito.')
    else:
        print('No se pudo eliminar el comentario.')


# Alias compatibles con las convenciones utilizadas por otros módulos.
get_comments_by_id = get_comment_by_id
post_comment = post_comments
update_comments = update_comment
delete_comments = delete_comment
