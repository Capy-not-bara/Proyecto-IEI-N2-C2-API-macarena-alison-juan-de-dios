import requests
from prettytable import PrettyTable
from auxiliares import url_posts

def crear_post(userId, title, body):
    url = url_posts
    publicacion = {"userId": userId, "title": title, "body": body}
    response = requests.post(url, json=publicacion)

    print(response.status_code)
    print(response.json())

def obtener_posts():
    respuesta = requests.get(url_posts)

    if respuesta.status_code == 200:
        publicaciones = respuesta.json()

        tabla_publicaciones = PrettyTable()
        tabla_publicaciones.field_names = ["ID", "User ID", "Title", "Body"]
        tabla_publicaciones.max_width = {"id": 3, "userId": 3, "title": 30, "body": 30}
        for pub in publicaciones:
            tabla_publicaciones.add_row([pub["id"], pub["userId"], pub["title"], pub["body"]])
        print(tabla_publicaciones)
    else:
        print("su solicitud no se pudo procesar")
        print(f'\n{respuesta.status_code}')


def actualizar_post():
    pass

def eliminar_post():
    pass


