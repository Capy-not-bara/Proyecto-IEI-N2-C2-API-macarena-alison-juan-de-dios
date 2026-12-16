"""Operaciones de negocio para el recurso users de JSONPlaceholder."""

from prettytable import PrettyTable

from auxiliares.urls import users_url
from negocio.cliente_http import leer_json_lista, leer_json_objeto, solicitar_api


def _respuesta_exitosa(respuesta):
    """Indica si el código HTTP corresponde a una respuesta exitosa."""
    return 200 <= respuesta.status_code < 300


def _formatear_direccion(address):
    """Convierte el objeto address en texto legible para la tabla."""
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
    """Convierte el objeto company en texto legible para la tabla."""
    if not isinstance(company, dict):
        return company or ''

    nombre = company.get('name', '')
    frase = company.get('catchPhrase', '')
    sector = company.get('bs', '')
    return ' - '.join(str(parte) for parte in (nombre, frase, sector) if parte)


def get_users(tabla: PrettyTable):
    """Carga todos los usuarios en la tabla recibida y la devuelve."""
    respuesta = solicitar_api('GET', users_url)
    if respuesta is None:
        return tabla

    if _respuesta_exitosa(respuesta) and respuesta.content:
        usuarios = leer_json_lista(respuesta, 'obtener los usuarios')
        if usuarios is None:
            return tabla

        tabla.field_names = [
            'Id',
            'Nombre',
            'Nombre de usuario',
            'Email',
            'Dirección',
            'Teléfono',
            'Sitio web',
            'Empresa',
        ]
        tabla.max_width = {
            'Id': 10,
            'Nombre': 30,
            'Nombre de usuario': 20,
            'Email': 30,
            'Dirección': 50,
            'Teléfono': 25,
            'Sitio web': 25,
            'Empresa': 40,
        }

        for user in usuarios:
            tabla.add_row([
                user.get('id', ''),
                user.get('name', ''),
                user.get('username', ''),
                user.get('email', ''),
                _formatear_direccion(user.get('address')),
                user.get('phone', ''),
                user.get('website', ''),
                _formatear_empresa(user.get('company')),
            ])
    elif _respuesta_exitosa(respuesta):
        print('La API no devolvió usuarios.')
    else:
        print('No se pudieron obtener los usuarios.')

    return tabla


def get_user_by_id(id_usuario):
    """Obtiene y devuelve un usuario por su ID."""
    respuesta = solicitar_api('GET', f'{users_url}/{id_usuario}')
    if respuesta is None:
        return None

    if _respuesta_exitosa(respuesta) and respuesta.content:
        return leer_json_objeto(respuesta, 'obtener el usuario')
    if _respuesta_exitosa(respuesta):
        print(f'La API no devolvió el usuario {id_usuario}.')
    else:
        print(f'No se pudo obtener el usuario {id_usuario}.')

    return None


def post_users(name, username='', email='', address=None, phone='', website='', company=None):
    """Crea un usuario de prueba."""
    if isinstance(name, dict):
        user = dict(name)
    else:
        user = {
            'name': name,
            'username': username,
            'email': email,
            'address': address or {},
            'phone': phone,
            'website': website,
            'company': company or {},
        }
    respuesta = solicitar_api('POST', users_url, json=user)
    if respuesta is None:
        return

    if _respuesta_exitosa(respuesta):
        print('Usuario creado con éxito:')
        if respuesta.content:
            datos = leer_json_objeto(respuesta, 'crear el usuario')
            if datos is not None:
                print(f'Info del usuario: {datos}')
    else:
        print('No se pudo crear el usuario.')


def update_user(id_usuario, name, username='', email='', address=None, phone='', website='', company=None):
    """Actualiza los datos de un usuario existente."""
    if isinstance(name, dict):
        user = dict(name)
    else:
        user = {
            'name': name,
            'username': username,
            'email': email,
            'address': address or {},
            'phone': phone,
            'website': website,
            'company': company or {},
        }
    respuesta = solicitar_api('PUT', f'{users_url}/{id_usuario}', json=user)
    if respuesta is None:
        return

    if _respuesta_exitosa(respuesta):
        print('Usuario actualizado con éxito:')
        if respuesta.content:
            datos = leer_json_objeto(respuesta, 'actualizar el usuario')
            if datos is not None:
                print(f'Info del usuario: {datos}')
    else:
        print('No se pudo actualizar el usuario.')


def delete_user(id_usuario):
    """Elimina el usuario indicado por su ID."""
    respuesta = solicitar_api('DELETE', f'{users_url}/{id_usuario}')
    if respuesta is None:
        return

    if _respuesta_exitosa(respuesta):
        print(f'Usuario {id_usuario} eliminado con éxito.')
    else:
        print('No se pudo eliminar el usuario.')


# Alias compatibles con las convenciones utilizadas por otros módulos.
post_user = post_users
update_users = update_user
get_users_by_id = get_user_by_id
delete_users = delete_user
