"""Interacción y presentación del recurso comments."""

from prettytable import HRuleStyle, PrettyTable

from negocio import (
    get_comments,
    get_comment_by_id,
    post_comments,
    update_comment,
    delete_comment,
)


def _solicitar_entero(mensaje):
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print('Ingrese un número entero válido.')


def _solicitar_id_comentario():
    while True:
        comment_id = _solicitar_entero('Ingrese ID del comentario [1-500]: ')
        if 1 <= comment_id <= 500:
            return comment_id
        print('El ID del comentario debe estar entre 1 y 500.')


def _solicitar_id_post():
    while True:
        post_id = _solicitar_entero('Ingrese ID de la publicación [1-100]: ')
        if 1 <= post_id <= 100:
            return post_id
        print('El ID de la publicación debe estar entre 1 y 100.')


def _solicitar_datos_comentario():
    post_id = _solicitar_id_post()
    name = input('Nombre: ').strip()
    email = input('Email: ').strip()
    body = input('Contenido del comentario: ').strip()
    return post_id, name, email, body


def obtener_comments():
    tabla_comments = get_comments(PrettyTable(hrules=HRuleStyle.ALL))
    if tabla_comments.rows:
        print(tabla_comments)


def obtener_comment_por_id():
    comment_id = _solicitar_id_comentario()
    comment = get_comment_by_id(comment_id)
    if comment is None:
        return

    tabla_comment = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_comment.field_names = [
        'Id',
        'Id Publicación',
        'Nombre',
        'Email',
        'Contenido',
    ]
    tabla_comment.add_row([
        comment.get('id', ''),
        comment.get('postId', ''),
        comment.get('name', ''),
        comment.get('email', ''),
        comment.get('body', ''),
    ])
    print(tabla_comment)


def crear_comment():
    post_comments(*_solicitar_datos_comentario())


def actualizar_comment():
    comment_id = _solicitar_id_comentario()
    update_comment(comment_id, *_solicitar_datos_comentario())


def eliminar_comment():
    delete_comment(_solicitar_id_comentario())


obtener_comentarios = obtener_comments
obtener_comentario_por_id = obtener_comment_por_id
crear_comentario = crear_comment
actualizar_comentario = actualizar_comment
eliminar_comentario = eliminar_comment