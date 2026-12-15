"""Utilidades para solicitudes y respuestas de JSONPlaceholder."""

import requests


def solicitar_api(metodo, url, **kwargs):
    """Ejecuta una solicitud HTTP con timeout y comunica errores de conexión."""
    try:
        return requests.request(metodo, url, timeout=10, **kwargs)
    except requests.exceptions.Timeout:
        print(f"La solicitud {metodo} a JSONPlaceholder agotó el tiempo de espera.")
    except requests.exceptions.RequestException as error:
        print(f"No se pudo completar la solicitud {metodo} a JSONPlaceholder: {error}")

    return None


def leer_json_lista(respuesta, contexto):
    """Lee una lista de objetos JSON y rechaza respuestas con forma inesperada."""
    try:
        datos = respuesta.json()
    except ValueError:
        print(f"La API devolvió JSON no válido al {contexto}.")
        return None

    if not isinstance(datos, list) or not all(
        isinstance(elemento, dict) for elemento in datos
    ):
        print(f"La API devolvió un formato inesperado al {contexto}.")
        return None

    return datos


def leer_json_objeto(respuesta, contexto):
    """Lee un objeto JSON y rechaza respuestas con forma inesperada."""
    try:
        datos = respuesta.json()
    except ValueError:
        print(f"La API devolvió JSON no válido al {contexto}.")
        return None

    if not isinstance(datos, dict):
        print(f"La API devolvió un formato inesperado al {contexto}.")
        return None

    return datos
