"""Interfaz de usuario para las operaciones disponibles sobre albums."""

from prettytable import PrettyTable, HRuleStyle

from negocio import get_albums, get_album_by_id, post_albums, update_album, delete_album


def _solicitar_entero(mensaje):
    """Solicita un entero y repite la entrada mientras no sea válido."""
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print('Ingrese un número entero válido.')


def _solicitar_id_album():
    """Solicita un ID de álbum dentro del rango disponible."""
    while True:
        album_id = _solicitar_entero('Ingrese ID del álbum [1-100]: ')
        if 1 <= album_id <= 100:
            return album_id
        print('El ID del álbum debe estar entre 1 y 100.')


def _solicitar_id_usuario():
    """Solicita un ID de usuario para asociar el álbum."""
    while True:
        user_id = _solicitar_entero('Ingrese ID de usuario [1-10]: ')
        if 1 <= user_id <= 10:
            return user_id
        print('El ID de usuario debe estar entre 1 y 10.')


def _solicitar_datos_album():
    """Solicita los campos propios de un álbum."""
    user_id = _solicitar_id_usuario()
    titulo = input('Título del álbum: ')
    return user_id, titulo


def obtener_albums():
    """Consulta los álbumes y los muestra en una tabla."""
    tabla_albums = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_albums = get_albums(tabla_albums)
    if len(tabla_albums.rows) > 0:
        print(tabla_albums)


def obtener_album_por_id():
    """Solicita un ID y muestra el álbum correspondiente."""
    album_id = _solicitar_id_album()
    album = get_album_by_id(album_id)
    if album is None:
        return

    tabla_album = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_album.field_names = ['Id', 'Id Usuario', 'Título']
    tabla_album.add_row([album['id'], album['userId'], album['title']])
    print(tabla_album)


def crear_album():
    """Solicita los datos requeridos y crea un álbum."""
    user_id, titulo = _solicitar_datos_album()
    post_albums(user_id, titulo)


def actualizar_album():
    """Solicita los datos de un álbum y actualiza sus campos."""
    album_id = _solicitar_id_album()
    user_id, titulo = _solicitar_datos_album()
    update_album(album_id, user_id, titulo)


def eliminar_album():
    """Solicita el ID de un álbum y lo elimina."""
    album_id = _solicitar_id_album()
    delete_album(album_id)
