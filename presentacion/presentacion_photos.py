"""Interacción y presentación del recurso photos."""

import re

from prettytable import HRuleStyle, PrettyTable

from auxiliares.validaciones import id_album_rango, id_photo_rango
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
        id_photo = _solicitar_entero('Ingrese ID de la foto [1-5000]: ')
        if id_photo_rango(id_photo):
            return id_photo


def _solicitar_id_album():
    while True:
        id_album = _solicitar_entero('Ingrese ID del álbum [1-100]: ')
        if id_album_rango(id_album):
            return id_album


def _solicitar_datos_foto():
    id_album = _solicitar_id_album()
    while True:
        title = input('Título de la foto: ').strip()
        if title:
            break
        print('El título no puede estar vacío.')
    while True:
        url = input('URL de la foto: ').strip()
        if re.fullmatch(r'https?://[A-Za-z0-9.-]+(?:/[A-Za-z0-9._~:/?#[\]@!$&\'()*+,;=%-]*)?', url, re.IGNORECASE):
            break
        print('Ingrese una URL válida que comience con http:// o https://.')
    while True:
        thumbnail_url = input('URL de la miniatura: ').strip()
        if re.fullmatch(r'https?://[A-Za-z0-9.-]+(?:/[A-Za-z0-9._~:/?#[\]@!$&\'()*+,;=%-]*)?', thumbnail_url, re.IGNORECASE):
            break
        print('Ingrese una URL válida que comience con http:// o https://.')
    return id_album, title, url, thumbnail_url


def obtener_photos():
    tabla_photos = get_photos(PrettyTable(hrules=HRuleStyle.ALL))
    if tabla_photos.rows:
        print(tabla_photos)


def obtener_photo_por_id():
    id_photo = _solicitar_id_foto()
    photo = get_photo_by_id(id_photo)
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
    id_photo = _solicitar_id_foto()
    update_photo(id_photo, *_solicitar_datos_foto())


def eliminar_photo():
    delete_photo(_solicitar_id_foto())


obtener_fotos = obtener_photos
obtener_foto_por_id = obtener_photo_por_id
crear_foto = crear_photo
actualizar_foto = actualizar_photo
eliminar_foto = eliminar_photo
