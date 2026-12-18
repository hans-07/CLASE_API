"""Interfaz de usuario para las operaciones disponibles sobre todos."""

from prettytable import PrettyTable, HRuleStyle

from negocio import get_todos, get_todo_by_id, post_todos, update_todo, delete_todo


def _solicitar_entero(mensaje):
    """Solicita un entero y repite la entrada mientras no sea válido."""
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print('Ingrese un número entero válido.')


def _solicitar_id_todo():
    """Solicita un ID de tarea dentro del rango disponible."""
    while True:
        todo_id = _solicitar_entero('Ingrese ID de tarea [1-200]: ')
        if 1 <= todo_id <= 200:
            return todo_id
        print('El ID de tarea debe estar entre 1 y 200.')


def _solicitar_id_usuario():
    """Solicita un ID de usuario para asociar la tarea."""
    while True:
        user_id = _solicitar_entero('Ingrese ID de usuario [1-10]: ')
        if 1 <= user_id <= 10:
            return user_id
        print('El ID de usuario debe estar entre 1 y 10.')


def _solicitar_completada():
    """Solicita el estado de la tarea y lo convierte en un booleano."""
    while True:
        respuesta = input('¿La tarea está completada? [s/n]: ').strip().lower()
        if respuesta in ('s', 'si', 'sí'):
            return True
        if respuesta in ('n', 'no'):
            return False
        print('Ingrese s para sí o n para no.')


def _solicitar_datos_todo():
    """Solicita los campos propios de una tarea."""
    user_id = _solicitar_id_usuario()
    titulo = input('Título de la tarea: ')
    completed = _solicitar_completada()
    return user_id, titulo, completed


def obtener_todos():
    """Consulta las tareas y las muestra en una tabla."""
    tabla_todos = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_todos = get_todos(tabla_todos)
    if len(tabla_todos.rows) > 0:
        print(tabla_todos)


def obtener_todo_por_id():
    """Solicita un ID y muestra la tarea correspondiente."""
    todo_id = _solicitar_id_todo()
    todo = get_todo_by_id(todo_id)
    if todo is None:
        return

    tabla_todo = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_todo.field_names = ['Id', 'Id Usuario', 'Tarea', 'Completada']
    tabla_todo.add_row([todo['id'], todo['userId'], todo['title'], todo['completed']])
    print(tabla_todo)


def crear_todo():
    """Solicita los datos requeridos y crea una tarea."""
    user_id, titulo, completed = _solicitar_datos_todo()
    post_todos(user_id, titulo, completed)


def actualizar_todo():
    """Solicita los datos de una tarea y actualiza sus campos."""
    todo_id = _solicitar_id_todo()
    user_id, titulo, completed = _solicitar_datos_todo()
    update_todo(todo_id, user_id, titulo, completed)


def eliminar_todo():
    """Solicita el ID de una tarea y la elimina."""
    todo_id = _solicitar_id_todo()
    delete_todo(todo_id)
