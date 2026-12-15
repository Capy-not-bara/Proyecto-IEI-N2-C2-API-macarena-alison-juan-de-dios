
from prettytable import PrettyTable, HRuleStyle

from auxiliares.validaciones import id_post_rango, id_usuario_rango
from negocio import get_posts, get_post_by_id, post_posts, update_post, delete_post


def _solicitar_entero(mensaje):
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print('Ingrese un número entero válido.')


def _solicitar_id_post():
    while True:
        id_post = _solicitar_entero('Ingrese ID de la publicación [1-100]: ')
        if id_post_rango(id_post):
            return id_post


def _solicitar_id_usuario():
    while True:
        id_usuario = _solicitar_entero('Ingrese ID de usuario [1-10]: ')
        if id_usuario_rango(id_usuario):
            return id_usuario


def obtener_posts():
    tabla_posts = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_posts = get_posts(tabla_posts)

    if len(tabla_posts.rows) > 0:
        print(tabla_posts)


def obtener_post_por_id():
    id_post = _solicitar_id_post()
    post = get_post_by_id(id_post)
    if post is None:
        return

    tabla_post = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_post.field_names = ['Id', 'Id Usuario', 'Título', 'Contenido']
    tabla_post.add_row([post['id'], post['userId'], post['title'], post['body']])
    print(tabla_post)


def crear_post():
    id_usuario = _solicitar_id_usuario()
    while True:
        titulo = input('Título de la Publicación: ').strip()
        if titulo:
            break
        print('El título no puede estar vacío.')
    while True:
        contenido = input('Contenido de la Publicación: ').strip()
        if contenido:
            break
        print('El contenido no puede estar vacío.')
    
    post_posts(id_usuario,titulo,contenido)


def actualizar_post():
    id_post = _solicitar_id_post()
    id_usuario = _solicitar_id_usuario()
    while True:
        titulo = input('Nuevo título de la Publicación: ').strip()
        if titulo:
            break
        print('El título no puede estar vacío.')
    while True:
        contenido = input('Nuevo contenido de la Publicación: ').strip()
        if contenido:
            break
        print('El contenido no puede estar vacío.')

    update_post(id_post, id_usuario, titulo, contenido)


def eliminar_post():
    id_post = _solicitar_id_post()
    delete_post(id_post)