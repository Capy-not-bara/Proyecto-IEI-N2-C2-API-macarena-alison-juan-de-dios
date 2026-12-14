"""Interacción y presentación del recurso photos."""

from prettytable import HRuleStyle, PrettyTable

from negocio import (
    get_photos,
    get_photo_by_id,
    post_photos,
    update_photo,
    delete_photo,
)


def _solicitar_entero(mensaje):
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print('Ingrese un número entero válido.')


def _solicitar_id_foto():
    while True:
        photo_id = _solicitar_entero('Ingrese ID de la foto [1-5000]: ')
        if 1 <= photo_id <= 5000:
            return photo_id
        print('El ID de la foto debe estar entre 1 y 5000.')


def _solicitar_id_album():
    while True:
        album_id = _solicitar_entero('Ingrese ID del álbum [1-100]: ')
        if 1 <= album_id <= 100:
            return album_id
        print('El ID del álbum debe estar entre 1 y 100.')


def _solicitar_datos_foto():
    album_id = _solicitar_id_album()
    title = input('Título de la foto: ').strip()
    url = input('URL de la foto: ').strip()
    thumbnail_url = input('URL de la miniatura: ').strip()
    return album_id, title, url, thumbnail_url


def obtener_photos():
    tabla_photos = get_photos(PrettyTable(hrules=HRuleStyle.ALL))
    if tabla_photos.rows:
        print(tabla_photos)


def obtener_photo_por_id():
    photo_id = _solicitar_id_foto()
    photo = get_photo_by_id(photo_id)
    if photo is None:
        return

    tabla_photo = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_photo.field_names = [
        'Id',
        'Id Álbum',
        'Título',
        'URL',
        'URL Miniatura',
    ]
    tabla_photo.add_row([
        photo.get('id', ''),
        photo.get('albumId', ''),
        photo.get('title', ''),
        photo.get('url', ''),
        photo.get('thumbnailUrl', ''),
    ])
    print(tabla_photo)


def crear_photo():
    post_photos(*_solicitar_datos_foto())


def actualizar_photo():
    photo_id = _solicitar_id_foto()
    update_photo(photo_id, *_solicitar_datos_foto())


def eliminar_photo():
    delete_photo(_solicitar_id_foto())


obtener_fotos = obtener_photos
obtener_foto_por_id = obtener_photo_por_id
crear_foto = crear_photo
actualizar_foto = actualizar_photo
eliminar_foto = eliminar_photo
