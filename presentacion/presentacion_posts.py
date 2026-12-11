from negocio import crear_post

def nuevo_post():
    try:
        user_id = int(input("Ingrese el ID del usuario: "))
        if user_id not in range(1, 11):
            print("ID de usuario inválido. Debe estar entre 1 y 10.")
            return
    except ValueError:
        print("Entrada inválida. Por favor, ingrese un número.")
        return

    title = input("Ingrese el título del post: ")
    body = input("Ingrese el contenido del post: ")
    crear_post(user_id, title, body)

def post_prueba():
    user_id = 1
    title = "Título de prueba"
    body = "Contenido de prueba"
    crear_post(user_id, title, body)

