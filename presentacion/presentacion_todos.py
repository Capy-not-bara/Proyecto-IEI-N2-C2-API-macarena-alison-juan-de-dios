"""Interacción y presentación del recurso todos."""

from prettytable import HRuleStyle, PrettyTable

from auxiliares.validaciones import id_todos_rango, id_usuario_rango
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
        id_todo = _solicitar_entero('Ingrese ID de la tarea [1-200]: ')
        if id_todos_rango(id_todo):
            return id_todo


def _solicitar_id_usuario():
    while True:
        id_usuario = _solicitar_entero('Ingrese ID de usuario [1-10]: ')
        if id_usuario_rango(id_usuario):
            return id_usuario


def _solicitar_completada():
    while True:
        respuesta = input('¿Tarea completada? [s/n]: ').strip().lower()
        if respuesta in ('s', 'si', 'sí', '1'):
            return True
        if respuesta in ('n', 'no', '0'):
            return False
        print('Ingrese s para sí o n para no.')


def _solicitar_datos_tarea():
    id_usuario = _solicitar_id_usuario()
    while True:
        title = input('Título de la tarea: ').strip()
        if title:
            break
        print('El título no puede estar vacío.')
    completed = _solicitar_completada()
    return id_usuario, title, completed


def obtener_todos():
    tabla_todos = get_todos(PrettyTable(hrules=HRuleStyle.ALL))
    if tabla_todos.rows:
        print(tabla_todos)


def obtener_todo_por_id():
    id_todo = _solicitar_id_tarea()
    todo = get_todo_by_id(id_todo)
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
    id_todo = _solicitar_id_tarea()
    update_todo(id_todo, *_solicitar_datos_tarea())


def eliminar_todo():
    delete_todo(_solicitar_id_tarea())


obtener_tareas = obtener_todos
obtener_tarea_por_id = obtener_todo_por_id
crear_tarea = crear_todo
actualizar_tarea = actualizar_todo
eliminar_tarea = eliminar_todo
