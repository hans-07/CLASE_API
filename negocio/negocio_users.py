"""Operaciones de negocio para el recurso users de JSONPlaceholder."""

import json
import requests
from prettytable import PrettyTable

from auxiliares.urls import users_url


def _respuesta_exitosa(respuesta):
    """Indica si el código HTTP corresponde a una respuesta exitosa."""
    return 200 <= respuesta.status_code < 300


def get_users(tabla: PrettyTable):
    """Carga los usuarios en la tabla recibida y la devuelve."""
    respuesta = requests.get(users_url)

    if _respuesta_exitosa(respuesta) and respuesta.content:
        tabla.field_names = ['Id', 'Nombre', 'Usuario', 'Correo', 'Dirección', 'Teléfono', 'Sitio Web', 'Empresa']
        tabla.max_width = {'Id': 6, 'Nombre': 20, 'Usuario': 18, 'Correo': 25, 'Dirección': 40, 'Teléfono': 20, 'Sitio Web': 22, 'Empresa': 35}
        for user in respuesta.json():
            tabla.add_row([
                user['id'], user['name'], user['username'], user['email'],
                json.dumps(user['address'], ensure_ascii=False), user['phone'],
                user['website'], json.dumps(user['company'], ensure_ascii=False)
            ])
    elif _respuesta_exitosa(respuesta):
        print('La API no devolvió usuarios.')
    else:
        print('No se pudieron obtener los usuarios.')

    return tabla


def get_user_by_id(user_id):
    """Obtiene y devuelve un usuario por su ID."""
    respuesta = requests.get(f'{users_url}/{user_id}')

    if _respuesta_exitosa(respuesta) and respuesta.content:
        return respuesta.json()
    if _respuesta_exitosa(respuesta):
        print(f'La API no devolvió el usuario {user_id}.')
    else:
        print(f'No se pudo obtener el usuario {user_id}.')
    return None


def post_users(name, username, email, address, phone, website, company):
    """Crea un usuario con sus objetos anidados address y company."""
    user = {'name': name, 'username': username, 'email': email, 'address': address, 'phone': phone, 'website': website, 'company': company}
    respuesta = requests.post(users_url, json=user)

    if _respuesta_exitosa(respuesta):
        print('Usuario creado con éxito:')
        if respuesta.content:
            print(f'Info del usuario: {respuesta.json()}')
    else:
        print('No se pudo crear el usuario.')


def update_user(user_id, name, username, email, address, phone, website, company):
    """Actualiza los datos de un usuario existente."""
    user = {'name': name, 'username': username, 'email': email, 'address': address, 'phone': phone, 'website': website, 'company': company}
    respuesta = requests.put(f'{users_url}/{user_id}', json=user)

    if _respuesta_exitosa(respuesta):
        print('Usuario actualizado con éxito:')
        if respuesta.content:
            print(f'Info del usuario: {respuesta.json()}')
    else:
        print('No se pudo actualizar el usuario.')


def delete_user(user_id):
    """Elimina el usuario indicado por su ID."""
    respuesta = requests.delete(f'{users_url}/{user_id}')

    if _respuesta_exitosa(respuesta):
        print(f'Usuario {user_id} eliminado con éxito.')
    else:
        print('No se pudo eliminar el usuario.')
