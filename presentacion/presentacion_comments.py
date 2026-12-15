"""Interacción y presentación del recurso comments."""

import re

from prettytable import HRuleStyle, PrettyTable

from auxiliares.validaciones import id_comentario_rango, id_post_rango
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
        id_comment = _solicitar_entero('Ingrese ID del comentario [1-500]: ')
        if id_comentario_rango(id_comment):
            return id_comment


def _solicitar_id_post():
    while True:
        id_post = _solicitar_entero('Ingrese ID de la publicación [1-100]: ')
        if id_post_rango(id_post):
            return id_post


def _solicitar_datos_comentario():
    id_post = _solicitar_id_post()
    while True:
        name = input('Nombre: ').strip()
        if name and all(
            caracter.isalpha() or caracter.isspace() or caracter in ".-'"
            for caracter in name
        ):
            break
        print('Ingrese un nombre válido sin números.')
    while True:
        email = input('Email: ').strip()
        if re.fullmatch(r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}', email):
            break
        print('Ingrese un email válido.')
    while True:
        body = input('Contenido del comentario: ').strip()
        if body:
            break
        print('El contenido no puede estar vacío.')
    return id_post, name, email, body


def obtener_comments():
    tabla_comments = get_comments(PrettyTable(hrules=HRuleStyle.ALL))
    if tabla_comments.rows:
        print(tabla_comments)


def obtener_comment_por_id():
    id_comment = _solicitar_id_comentario()
    comment = get_comment_by_id(id_comment)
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
    id_comment = _solicitar_id_comentario()
    update_comment(id_comment, *_solicitar_datos_comentario())


def eliminar_comment():
    delete_comment(_solicitar_id_comentario())


obtener_comentarios = obtener_comments
obtener_comentario_por_id = obtener_comment_por_id
crear_comentario = crear_comment
actualizar_comentario = actualizar_comment
eliminar_comentario = eliminar_comment