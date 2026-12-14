"""Interacción y presentación del recurso albums."""

from prettytable import HRuleStyle, PrettyTable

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
        album_id = _solicitar_entero('Ingrese ID del álbum [1-100]: ')
        if 1 <= album_id <= 100:
            return album_id
        print('El ID del álbum debe estar entre 1 y 100.')


def _solicitar_id_usuario():
    while True:
        user_id = _solicitar_entero('Ingrese ID de usuario [1-10]: ')
        if 1 <= user_id <= 10:
            return user_id
        print('El ID de usuario debe estar entre 1 y 10.')


def _solicitar_datos_album():
    user_id = _solicitar_id_usuario()
    title = input('Título del álbum: ').strip()
    return user_id, title


def obtener_albums():
    tabla_albums = get_albums(PrettyTable(hrules=HRuleStyle.ALL))
    if tabla_albums.rows:
        print(tabla_albums)


def obtener_album_por_id():
    album_id = _solicitar_id_album()
    album = get_album_by_id(album_id)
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
    album_id = _solicitar_id_album()
    update_album(album_id, *_solicitar_datos_album())


def eliminar_album():
    delete_album(_solicitar_id_album())


obtener_albumes = obtener_albums
