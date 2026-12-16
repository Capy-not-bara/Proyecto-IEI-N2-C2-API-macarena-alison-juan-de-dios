"""Interacción y presentación del recurso users."""

import re

from prettytable import PrettyTable, HRuleStyle

from auxiliares import id_usuario_rango
from negocio import (
    get_users,
    get_user_by_id,
    post_users,
    update_user,
    delete_user,
)


def _solicitar_entero(mensaje):
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print('Ingrese un número entero válido.')


def _solicitar_coordenada(mensaje, limite_inferior, limite_superior):
    while True:
        coordenada = input(mensaje).strip()
        try:
            valor = float(coordenada)
        except ValueError:
            print('Ingrese una coordenada numérica válida.')
            continue
        if limite_inferior <= valor <= limite_superior:
            return coordenada
        print(
            f'Ingrese una coordenada entre '
            f'{limite_inferior} y {limite_superior}.'
        )


def _solicitar_id_usuario():
    while True:
        id_usuario = _solicitar_entero('Ingrese ID del usuario [1-10]: ')
        if id_usuario_rango(id_usuario):
            return id_usuario


def _solicitar_usuario():
    while True:
        nombre = input('Nombre: ').strip()
        if nombre and all(
            caracter.isalpha() or caracter.isspace() or caracter in ".-'"
            for caracter in nombre
        ):
            break
        print('Ingrese un nombre válido sin números.')

    while True:
        username = input('Nombre de usuario: ').strip()
        if username and all(
            caracter.isalnum() or caracter in "._-"
            for caracter in username
        ):
            break
        print('El nombre de usuario solo puede contener letras, números, puntos, guiones bajos y guiones.')

    while True:
        email = input('Email: ').strip()
        if re.fullmatch(r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}', email):
            break
        print('Ingrese un email válido.')

    while True:
        calle = input('Calle: ').strip()
        if calle:
            break
        print('La calle no puede estar vacía.')

    while True:
        suite = input('Suite: ').strip()
        if suite:
            break
        print('La suite no puede estar vacía.')

    while True:
        ciudad = input('Ciudad: ').strip()
        if ciudad:
            break
        print('La ciudad no puede estar vacía.')

    while True:
        codigo_postal = input('Código postal: ').strip()
        if re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9 -]{2,11}', codigo_postal):
            break
        print('Ingrese un código postal válido.')

    latitud = _solicitar_coordenada('Latitud [-90, 90]: ', -90, 90)
    longitud = _solicitar_coordenada('Longitud [-180, 180]: ', -180, 180)

    while True:
        telefono = input('Teléfono: ').strip()
        formato_telefono = re.fullmatch(
            r'\+?([0-9(). -]{7,20})(?:\s*[xX]\s*\d{1,10})?',
            telefono,
        )
        if formato_telefono and sum(
            caracter.isdigit() for caracter in formato_telefono.group(1)
        ) >= 7:
            break
        print('Ingrese un teléfono válido con al menos 7 dígitos.')

    while True:
        sitio_web = input('Sitio web: ').strip()
        if re.fullmatch(
            r'(?:https?://)?[A-Za-z0-9.-]+\.[A-Za-z]{2,}'
            r'(?:/[A-Za-z0-9._~:/?#[\]@!$&\'()*+,;=%-]*)?',
            sitio_web,
            re.IGNORECASE,
        ):
            break
        print('Ingrese un sitio web válido, por ejemplo hildegard.org.')

    while True:
        empresa = input('Nombre de la empresa: ').strip()
        if empresa:
            break
        print('El nombre de la empresa no puede estar vacío.')

    while True:
        eslogan = input('Eslogan de la empresa: ').strip()
        if eslogan:
            break
        print('El eslogan no puede estar vacío.')

    while True:
        sector = input('Sector de la empresa: ').strip()
        if sector:
            break
        print('El sector no puede estar vacío.')

    address = {
        'street': calle,
        'suite': suite,
        'city': ciudad,
        'zipcode': codigo_postal,
        'geo': {
            'lat': latitud,
            'lng': longitud,
        },
    }
    company = {
        'name': empresa,
        'catchPhrase': eslogan,
        'bs': sector,
    }

    return nombre, username, email, address, telefono, sitio_web, company


def _formatear_direccion(address):
    if not isinstance(address, dict):
        return address or ''

    partes = [
        address.get('street'),
        address.get('suite'),
        address.get('city'),
        address.get('zipcode'),
    ]
    geo = address.get('geo')
    if isinstance(geo, dict) and (
        geo.get('lat') is not None or geo.get('lng') is not None
    ):
        partes.append(f"Geo: {geo.get('lat', '')}, {geo.get('lng', '')}")
    return ', '.join(str(parte) for parte in partes if parte)


def _formatear_empresa(company):
    if not isinstance(company, dict):
        return company or ''

    partes = [
        company.get('name'),
        company.get('catchPhrase'),
        company.get('bs'),
    ]
    return ' - '.join(str(parte) for parte in partes if parte)


def obtener_users():
    tabla_users = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_users = get_users(tabla_users)

    if len(tabla_users.rows) > 0:
        print(tabla_users)


def obtener_user_por_id():
    id_usuario = _solicitar_id_usuario()
    user = get_user_by_id(id_usuario)
    if user is None:
        return

    tabla_user = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_user.field_names = [
        'Id',
        'Nombre',
        'Nombre de usuario',
        'Email',
        'Dirección',
        'Teléfono',
        'Sitio web',
        'Empresa',
    ]
    tabla_user.add_row([
        user.get('id', ''),
        user.get('name', ''),
        user.get('username', ''),
        user.get('email', ''),
        _formatear_direccion(user.get('address')),
        user.get('phone', ''),
        user.get('website', ''),
        _formatear_empresa(user.get('company')),
    ])
    print(tabla_user)


def crear_user():
    datos = _solicitar_usuario()
    post_users(*datos)


def actualizar_user():
    id_usuario = _solicitar_id_usuario()
    datos = _solicitar_usuario()
    update_user(id_usuario, *datos)


def eliminar_user():
    id_usuario = _solicitar_id_usuario()
    delete_user(id_usuario)


# Alias en español para facilitar su uso desde otros módulos.
obtener_usuarios = obtener_users
obtener_usuario_por_id = obtener_user_por_id
crear_usuario = crear_user
actualizar_usuario = actualizar_user
eliminar_usuario = eliminar_user