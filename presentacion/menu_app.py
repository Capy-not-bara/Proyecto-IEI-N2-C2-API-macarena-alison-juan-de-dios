from auxiliares import (
    menu_principal, 
    menu_post, 
    menu_comentario, 
    menu_album, menu_foto, 
    menu_todo, 
    menu_usuario,
    nombre_app
)

from negocio import obtener_posts
from presentacion.presentacion_posts import nuevo_post

def cargar_menu_principal():
    print(f"{nombre_app}")
    print(f"{'='*len(nombre_app)}")

    while True:
        for numero, opcion in menu_principal.items():
            print(f"{numero}. {opcion}")
            try:
                opcion_principal = int (input(f"Seleccione una opción:[0-{len(menu_principal)-1}]: "))
            except ValueError:
                print("Entrada inválida. Por favor, ingrese un número.")

        match opcion_principal:
            case '1':
                cargar_submenu(menu_post)
            case '2':
                cargar_submenu(menu_comentario)
            case '3':
                cargar_submenu(menu_album)
            case '4':
                cargar_submenu(menu_foto)
            case '5':
                cargar_submenu(menu_todo)
            case '6':
                cargar_submenu(menu_usuario)
            case '0':
                print("Saliendo del programa...")
                break
            case _:
                print("Opción inválida. Porfavor, seleccione una opción válida.")

def cargar_submenu(submenu):
    print("=" * 20)

    while True:
        for numero, opcion in submenu.items():
            print(f"[{numero}] {opcion}")
        try:
            opcion_submenu = int (input(f"Seleccione una opción:[0-{len(submenu)-1}]: "))
        except ValueError:
            print("Entrada inválida. Por favor, ingrese un número.")

        match opcion_submenu:
            case '1':
                obtener_posts()
            case '2':
                nuevo_post()
            case '3':
                print("Actualizar post")
            case '4':
                print("Eliminar post")
            case '0':
                print("Volviendo al menú principal...")
                break
            case _:
                print("Opción inválida. Por favor, seleccione una opción válida.")