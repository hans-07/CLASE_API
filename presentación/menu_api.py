"""Menús para seleccionar recursos y operaciones de JSONPlaceholder."""

from auxiliares import grupos
from presentación.presentacion_posts import obtener_posts, obtener_post_por_id, crear_post, actualizar_post, eliminar_post
from presentación.presentacion_comments import obtener_comments, obtener_comment_por_id, crear_comment, actualizar_comment, eliminar_comment
from presentación.presentacion_albums import obtener_albums, obtener_album_por_id, crear_album, actualizar_album, eliminar_album
from presentación.presentacion_photos import obtener_photos, obtener_photo_por_id, crear_photo, actualizar_photo, eliminar_photo
from presentación.presentacion_todos import obtener_todos, obtener_todo_por_id, crear_todo, actualizar_todo, eliminar_todo
from presentación.presentacion_users import obtener_users, obtener_user_por_id, crear_user, actualizar_user, eliminar_user


def _menu_operaciones(nombre, obtener_todos_fn, obtener_por_id_fn, crear_fn, actualizar_fn, eliminar_fn):
    """Muestra el submenú CRUD para el recurso seleccionado."""
    acciones = {
        "1": ("GET (todos)", obtener_todos_fn),
        "2": ("GET por ID", obtener_por_id_fn),
        "3": ("POST", crear_fn),
        "4": ("PUT", actualizar_fn),
        "5": ("DELETE", eliminar_fn),
    }

    while True:
        print(f"\n=== Operaciones de {nombre} ===")
        for opcion, (metodo, _) in acciones.items():
            print(f"{opcion}. {metodo}")
        print("6. Volver al menú principal")

        seleccion = input("Seleccione una operación [1-6]: ").strip()
        if seleccion == "6":
            return
        if seleccion in acciones:
            acciones[seleccion][1]()
        else:
            print("Opción no válida. Intente nuevamente.")


def menu_posts():
    """Solicita y ejecuta una operación CRUD para el grupo posts."""
    _menu_operaciones("posts", obtener_posts, obtener_post_por_id, crear_post, actualizar_post, eliminar_post)


def menu_comments():
    """Solicita y ejecuta una operación CRUD para el grupo comments."""
    _menu_operaciones("comments", obtener_comments, obtener_comment_por_id, crear_comment, actualizar_comment, eliminar_comment)


def menu_albums():
    """Solicita y ejecuta una operación CRUD para el grupo albums."""
    _menu_operaciones("albums", obtener_albums, obtener_album_por_id, crear_album, actualizar_album, eliminar_album)


def menu_photos():
    """Solicita y ejecuta una operación CRUD para el grupo photos."""
    _menu_operaciones("photos", obtener_photos, obtener_photo_por_id, crear_photo, actualizar_photo, eliminar_photo)


def menu_todos():
    """Solicita y ejecuta una operación CRUD para el grupo todos."""
    _menu_operaciones("todos", obtener_todos, obtener_todo_por_id, crear_todo, actualizar_todo, eliminar_todo)


def menu_users():
    """Solicita y ejecuta una operación CRUD para el grupo users."""
    _menu_operaciones("users", obtener_users, obtener_user_por_id, crear_user, actualizar_user, eliminar_user)


def menu_principal():
    """Muestra los recursos disponibles y abre el submenú seleccionado."""
    menus = {
        "posts": menu_posts,
        "comments": menu_comments,
        "albums": menu_albums,
        "photos": menu_photos,
        "todos": menu_todos,
        "users": menu_users,
    }

    while True:
        print("\n=== Menú principal ===")
        for opcion, grupo in grupos.items():
            print(f"{opcion}. {grupo}")
        print("0. Salir")

        seleccion = input("Seleccione el grupo de datos [0-6]: ").strip()
        if seleccion == "0":
            print("Hasta luego.")
            return
        if seleccion in grupos:
            grupo = grupos[seleccion]
            print(f"Grupo seleccionado: {grupo}")
            menus[grupo]()
        else:
            print("Opción no válida. Intente nuevamente.")
