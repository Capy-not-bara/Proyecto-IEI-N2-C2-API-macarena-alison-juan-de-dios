import contextlib
import io
import unittest
from unittest.mock import Mock, patch

from auxiliares.urls import users_url
from negocio.negocio_users import post_users, update_user
from presentacion.presentacion_users import _solicitar_usuario


class PresentacionUsersTests(unittest.TestCase):
    def test_usuario_acepta_campos_de_jsonplaceholder(self):
        entradas = [
            'Test User',
            'test_user',
            'test@example.test',
            'Main St',
            'Suite 1',
            'Test City',
            '12345',
            '91',
            '-37.3159',
            '81.1496',
            '123-456',
            '1-770-736-8031 x56442',
            'hildegard.org',
            'Example Co',
            'Test slogan',
            'software',
        ]
        salida = io.StringIO()

        with patch('builtins.input', side_effect=entradas), contextlib.redirect_stdout(salida):
            usuario = _solicitar_usuario()

        self.assertEqual(usuario[4], '1-770-736-8031 x56442')
        self.assertEqual(
            usuario[3],
            {
                'street': 'Main St',
                'suite': 'Suite 1',
                'city': 'Test City',
                'zipcode': '12345',
                'geo': {'lat': '-37.3159', 'lng': '81.1496'},
            },
        )
        self.assertEqual(usuario[5], 'hildegard.org')
        self.assertIn(
            'Ingrese un teléfono válido con al menos 7 dígitos.',
            salida.getvalue(),
        )
        self.assertIn('Ingrese una coordenada entre -90 y 90.', salida.getvalue())

    def test_formateadores_de_direccion_muestran_geo(self):
        from negocio.negocio_users import _formatear_direccion as formatear_negocio
        from presentacion.presentacion_users import _formatear_direccion as formatear_presentacion

        direccion = {
            'street': 'Kulas Light',
            'suite': 'Apt. 556',
            'city': 'Gwenborough',
            'zipcode': '92998-3874',
            'geo': {'lat': '-37.3159', 'lng': '81.1496'},
        }

        for formatear in (formatear_negocio, formatear_presentacion):
            with self.subTest(formatear=formatear.__module__):
                texto = formatear(direccion)
                self.assertIn('-37.3159', texto)
                self.assertIn('81.1496', texto)

    def test_post_y_put_envian_el_esquema_completo_de_usuario(self):
        usuario = {
            'name': 'Leanne Graham',
            'username': 'Bret',
            'email': 'Sincere@april.biz',
            'address': {
                'street': 'Kulas Light',
                'suite': 'Apt. 556',
                'city': 'Gwenborough',
                'zipcode': '92998-3874',
                'geo': {'lat': '-37.3159', 'lng': '81.1496'},
            },
            'phone': '1-770-736-8031 x56442',
            'website': 'hildegard.org',
            'company': {
                'name': 'Romaguera-Crona',
                'catchPhrase': 'Multi-layered client-server neural-net',
                'bs': 'harness real-time e-markets',
            },
        }
        respuesta = Mock(status_code=201, content=b'{}')
        respuesta.json.return_value = usuario
        salida = io.StringIO()

        with patch(
            'negocio.negocio_users.solicitar_api',
            return_value=respuesta,
        ) as solicitar_api, contextlib.redirect_stdout(salida):
            post_users(
                usuario['name'],
                usuario['username'],
                usuario['email'],
                usuario['address'],
                usuario['phone'],
                usuario['website'],
                usuario['company'],
            )

        solicitar_api.assert_called_once_with(
            'POST',
            users_url,
            json=usuario,
        )

        respuesta.status_code = 200
        solicitar_api.reset_mock()
        with patch(
            'negocio.negocio_users.solicitar_api',
            return_value=respuesta,
        ) as solicitar_api, contextlib.redirect_stdout(salida):
            update_user(
                1,
                usuario['name'],
                usuario['username'],
                usuario['email'],
                usuario['address'],
                usuario['phone'],
                usuario['website'],
                usuario['company'],
            )

        solicitar_api.assert_called_once_with(
            'PUT',
            f'{users_url}/1',
            json=usuario,
        )


if __name__ == '__main__':
    unittest.main()
