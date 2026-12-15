"""Interacción y presentación del recurso albums."""

from prettytable import HRuleStyle, PrettyTable

from auxiliares.validaciones import id_album_rango, id_usuario_rango
from negocio import (
    get_albums,
    get_album_by_id,
    post_albums,
    update_album,
    delete_album,
)


def _solicitar_entero(mensaje):
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print('Ingrese un número entero válido.')


def _solicitar_id_album():
    while True:
        id_album = _solicitar_entero('Ingrese ID del álbum [1-100]: ')
        if id_album_rango(id_album):
            return id_album


def _solicitar_id_usuario():
    while True:
        id_usuario = _solicitar_entero('Ingrese ID de usuario [1-10]: ')
        if id_usuario_rango(id_usuario):
            return id_usuario


def _solicitar_datos_album():
    id_usuario = _solicitar_id_usuario()
    while True:
        title = input('Título del álbum: ').strip()
        if title:
            break
        print('El título no puede estar vacío.')
    return id_usuario, title


def obtener_albums():
    tabla_albums = get_albums(PrettyTable(hrules=HRuleStyle.ALL))
    if tabla_albums.rows:
        print(tabla_albums)


def obtener_album_por_id():
    id_album = _solicitar_id_album()
    album = get_album_by_id(id_album)
    if album is None:
        return

    tabla_album = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_album.field_names = ['Id', 'Id Usuario', 'Título']
    tabla_album.add_row([
        album.get('id', ''),
        album.get('userId', ''),
        album.get('title', ''),
    ])
    print(tabla_album)


def crear_album():
    post_albums(*_solicitar_datos_album())


def actualizar_album():
    id_album = _solicitar_id_album()
    update_album(id_album, *_solicitar_datos_album())


def eliminar_album():
    delete_album(_solicitar_id_album())


obtener_albumes = obtener_albums
