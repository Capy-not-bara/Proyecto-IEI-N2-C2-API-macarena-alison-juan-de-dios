"""Interacción y presentación del recurso users."""

from prettytable import PrettyTable, HRuleStyle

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


def _solicitar_id_usuario():
    while True:
        id_usuario = _solicitar_entero('Ingrese ID del usuario [1-10]: ')
        if 1 <= id_usuario <= 10:
            return id_usuario
        print('El ID del usuario debe estar entre 1 y 10.')


def _solicitar_usuario():
    nombre = input('Nombre: ').strip()
    username = input('Nombre de usuario: ').strip()
    email = input('Email: ').strip()

    calle = input('Calle: ').strip()
    suite = input('Suite: ').strip()
    ciudad = input('Ciudad: ').strip()
    codigo_postal = input('Código postal: ').strip()

    telefono = input('Teléfono: ').strip()
    sitio_web = input('Sitio web: ').strip()
    empresa = input('Nombre de la empresa: ').strip()
    eslogan = input('Eslogan de la empresa: ').strip()
    sector = input('Sector de la empresa: ').strip()

    address = {
        'street': calle,
        'suite': suite,
        'city': ciudad,
        'zipcode': codigo_postal,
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