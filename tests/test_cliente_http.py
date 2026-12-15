import contextlib
import io
import unittest
from unittest.mock import Mock, patch

from negocio.cliente_http import (
    leer_json_lista,
    leer_json_objeto,
    solicitar_api,
)


class ClienteHttpTests(unittest.TestCase):
    @patch('negocio.cliente_http.requests.request')
    def test_solicitud_usa_timeout_y_reenvia_datos(self, request):
        respuesta = object()
        request.return_value = respuesta

        resultado = solicitar_api('POST', 'https://example.test/items', json={'id': 1})

        self.assertIs(resultado, respuesta)
        request.assert_called_once_with(
            'POST',
            'https://example.test/items',
            timeout=10,
            json={'id': 1},
        )

    @patch('negocio.cliente_http.requests.request')
    def test_error_de_red_se_muestra_y_se_devuelve_none(self, request):
        import requests

        request.side_effect = requests.exceptions.Timeout
        salida = io.StringIO()

        with contextlib.redirect_stdout(salida):
            resultado = solicitar_api('GET', 'https://example.test/items')

        self.assertIsNone(resultado)
        self.assertIn('agotó el tiempo de espera', salida.getvalue())

    def test_respuestas_json_invalidas_o_con_forma_incorrecta_se_rechazan(self):
        respuesta = Mock()
        respuesta.json.return_value = {'id': 1}
        salida = io.StringIO()

        with contextlib.redirect_stdout(salida):
            lista = leer_json_lista(respuesta, 'listar items')
        self.assertIsNone(lista)
        self.assertIn('formato inesperado', salida.getvalue())

        respuesta.json.side_effect = ValueError
        with contextlib.redirect_stdout(salida):
            objeto = leer_json_objeto(respuesta, 'leer item')
        self.assertIsNone(objeto)
        self.assertIn('JSON no válido', salida.getvalue())


if __name__ == '__main__':
    unittest.main()
