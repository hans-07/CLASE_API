import requests
from prettytable import PrettyTable

from auxiliares.urls import comments_url

def _respuesta_exitosa(respuesta):
    """Indica si el código HTTP corresponde a una respuesta exitosa."""
    return 200 <= respuesta.status_code < 300

def get_comments(tabla:PrettyTable):
    """Carga las publicaciones en la tabla recibida y la devuelve."""
    respuesta = requests.get(comments_url)

    if _respuesta_exitosa(respuesta) and respuesta.content:
        tabla.field_names = ['Id','Id Usuario','Name','Email','Body']
        tabla.max_width = {
            'Id':100,
            'Id Usuario':500,
            'Name':100,
            'Email':100,
            'Body':100
        }
        
        for comment in respuesta.json():
            tabla.add_row([comment['id'], comment['userId'], comment['name'], comment['email'], comment['body']])
    elif _respuesta_exitosa(respuesta):
        print('La API no devolvió comentarios.')
    else:
        print('No se pudieron obtener los comentarios.')

    return tabla