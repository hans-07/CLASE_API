
from prettytable import PrettyTable, HRuleStyle

from negocio import get_comments, get_comments_by_id
#post_posts, update_post, delete_post

def _solicitar_entero(mensaje):
    """Solicita un entero y repite la entrada mientras no sea válido."""
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print('Ingrese un número entero válido.')


def _solicitar_id_comments():
    """Solicita un ID de comentario dentro del rango disponible."""
    while True:
        id_post = _solicitar_entero('Ingrese ID de la publicación [1-100]: ')
        if 1 <= id_post <= 100:
            return id_post
        print('El ID de la publicación debe estar entre 1 y 100.')


def get_comments_by_id(post_id):
    """Obtiene y devuelve una publicación por su ID."""
    respuesta = requests.get(f'{comments_url}/{comments_id}')

    if _respuesta_exitosa(respuesta) and respuesta.content:
        return respuesta.json()
    if _respuesta_exitosa(respuesta):
        print(f'La API no devolvió la publicación {comments_id}.')
    else:
        print(f'No se pudo obtener la publicación {comments_id}.')

    return None
