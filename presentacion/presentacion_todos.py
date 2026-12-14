"""Interacción y presentación del recurso todos."""

from prettytable import HRuleStyle, PrettyTable

from negocio import (
    get_todos,
    get_todo_by_id,
    post_todos,
    update_todo,
    delete_todo,
)


def _solicitar_entero(mensaje):
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print('Ingrese un número entero válido.')


def _solicitar_id_tarea():
    while True:
        todo_id = _solicitar_entero('Ingrese ID de la tarea [1-200]: ')
        if 1 <= todo_id <= 200:
            return todo_id
        print('El ID de la tarea debe estar entre 1 y 200.')


def _solicitar_id_usuario():
    while True:
        user_id = _solicitar_entero('Ingrese ID de usuario [1-10]: ')
        if 1 <= user_id <= 10:
            return user_id
        print('El ID de usuario debe estar entre 1 y 10.')


def _solicitar_completada():
    while True:
        respuesta = input('¿Tarea completada? [s/n]: ').strip().lower()
        if respuesta in ('s', 'si', 'sí', '1'):
            return True
        if respuesta in ('n', 'no', '0'):
            return False
        print('Ingrese s para sí o n para no.')


def _solicitar_datos_tarea():
    user_id = _solicitar_id_usuario()
    title = input('Título de la tarea: ').strip()
    completed = _solicitar_completada()
    return user_id, title, completed


def obtener_todos():
    tabla_todos = get_todos(PrettyTable(hrules=HRuleStyle.ALL))
    if tabla_todos.rows:
        print(tabla_todos)


def obtener_todo_por_id():
    todo_id = _solicitar_id_tarea()
    todo = get_todo_by_id(todo_id)
    if todo is None:
        return

    tabla_todo = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_todo.field_names = ['Id', 'Id Usuario', 'Título', 'Completada']
    tabla_todo.add_row([
        todo.get('id', ''),
        todo.get('userId', ''),
        todo.get('title', ''),
        todo.get('completed', ''),
    ])
    print(tabla_todo)


def crear_todo():
    post_todos(*_solicitar_datos_tarea())


def actualizar_todo():
    todo_id = _solicitar_id_tarea()
    update_todo(todo_id, *_solicitar_datos_tarea())


def eliminar_todo():
    delete_todo(_solicitar_id_tarea())


obtener_tareas = obtener_todos
obtener_tarea_por_id = obtener_todo_por_id
crear_tarea = crear_todo
actualizar_tarea = actualizar_todo
eliminar_tarea = eliminar_todo
