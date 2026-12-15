
def id_post_rango(id_post):
    if 1 <= id_post <= 100:
        return True
    print("El ID del post debe estar en el rango 1-100.")
    return False


def id_usuario_rango(id_usuario):
    if 1 <= id_usuario <= 10:
        return True
    print("El ID del usuario debe estar en el rango 1-10.")
    return False

def id_comentario_rango(id_comment):
    if 1<= id_comment <= 500:
        return True
    print("El id de comentario debe estar en el rango 1-500")    
    return False

def id_album_rango(id_album):
    if 1<= id_album <= 100:
        return True
    print("El id de albun debe estar en el rango 1-100")
    return False

def id_photo_rango(id_photo):
    if 1<= id_photo <= 5000:
        return True
    print("El id de la foto debe estar en el rango 1-5000")
    return False

def id_todos_rango(id_todo):
    if 1 <= id_todo <= 200:
        return True
    print("El ID de la tarea debe estar en el rango 1-200.")
    return False

