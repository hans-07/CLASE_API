"""Interfaz de usuario para las operaciones disponibles sobre photos."""

from prettytable import PrettyTable, HRuleStyle

from negocio import get_photos, get_photo_by_id, post_photos, update_photo, delete_photo


def _solicitar_entero(mensaje):
    """Solicita un entero y repite la entrada mientras no sea válido."""
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print('Ingrese un número entero válido.')


def _solicitar_id_photo():
    """Solicita un ID de fotografía dentro del rango disponible."""
    while True:
        photo_id = _solicitar_entero('Ingrese ID de fotografía [1-5000]: ')
        if 1 <= photo_id <= 5000:
            return photo_id
        print('El ID de fotografía debe estar entre 1 y 5000.')


def _solicitar_id_album():
    """Solicita un ID de álbum para asociar la fotografía."""
    while True:
        album_id = _solicitar_entero('Ingrese ID de álbum [1-100]: ')
        if 1 <= album_id <= 100:
            return album_id
        print('El ID de álbum debe estar entre 1 y 100.')


def _solicitar_datos_photo():
    """Solicita los campos propios de una fotografía."""
    album_id = _solicitar_id_album()
    titulo = input('Título de la fotografía: ')
    url = input('URL de la fotografía: ')
    thumbnail_url = input('URL de la miniatura: ')
    return album_id, titulo, url, thumbnail_url


def obtener_photos():
    """Consulta las fotografías y las muestra en una tabla."""
    tabla_photos = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_photos = get_photos(tabla_photos)
    if len(tabla_photos.rows) > 0:
        print(tabla_photos)


def obtener_photo_por_id():
    """Solicita un ID y muestra la fotografía correspondiente."""
    photo_id = _solicitar_id_photo()
    photo = get_photo_by_id(photo_id)
    if photo is None:
        return

    tabla_photo = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_photo.field_names = ['Id', 'Id Álbum', 'Título', 'URL', 'URL Miniatura']
    tabla_photo.add_row([photo['id'], photo['albumId'], photo['title'], photo['url'], photo['thumbnailUrl']])
    print(tabla_photo)


def crear_photo():
    """Solicita los datos requeridos y crea una fotografía."""
    album_id, titulo, url, thumbnail_url = _solicitar_datos_photo()
    post_photos(album_id, titulo, url, thumbnail_url)


def actualizar_photo():
    """Solicita los datos de una fotografía y actualiza sus campos."""
    photo_id = _solicitar_id_photo()
    album_id, titulo, url, thumbnail_url = _solicitar_datos_photo()
    update_photo(photo_id, album_id, titulo, url, thumbnail_url)


def eliminar_photo():
    """Solicita el ID de una fotografía y la elimina."""
    photo_id = _solicitar_id_photo()
    delete_photo(photo_id)
