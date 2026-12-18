"""Interfaz de usuario para las operaciones disponibles sobre users."""

from prettytable import PrettyTable, HRuleStyle

from negocio import get_users, get_user_by_id, post_users, update_user, delete_user


def _solicitar_entero(mensaje):
    """Solicita un entero y repite la entrada mientras no sea válido."""
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print('Ingrese un número entero válido.')


def _solicitar_id_user():
    """Solicita un ID de usuario dentro del rango disponible."""
    while True:
        user_id = _solicitar_entero('Ingrese ID de usuario [1-10]: ')
        if 1 <= user_id <= 10:
            return user_id
        print('El ID de usuario debe estar entre 1 y 10.')


def _solicitar_datos_user():
    """Solicita los campos de usuario y sus objetos address y company."""
    nombre = input('Nombre: ')
    username = input('Nombre de usuario: ')
    email = input('Correo: ')
    print('Datos de address')
    address = {
        'street': input('Calle: '),
        'suite': input('Departamento/oficina: '),
        'city': input('Ciudad: '),
        'zipcode': input('Código postal: '),
        'geo': {'lat': input('Latitud: '), 'lng': input('Longitud: ')}
    }
    phone = input('Teléfono: ')
    website = input('Sitio web: ')
    print('Datos de company')
    company = {
        'name': input('Nombre de la empresa: '),
        'catchPhrase': input('Frase de la empresa: '),
        'bs': input('Actividad de la empresa: ')
    }
    return nombre, username, email, address, phone, website, company


def obtener_users():
    """Consulta los usuarios y los muestra en una tabla."""
    tabla_users = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_users = get_users(tabla_users)
    if len(tabla_users.rows) > 0:
        print(tabla_users)


def obtener_user_por_id():
    """Solicita un ID y muestra el usuario correspondiente."""
    user_id = _solicitar_id_user()
    user = get_user_by_id(user_id)
    if user is None:
        return

    tabla_user = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_user.field_names = ['Id', 'Nombre', 'Usuario', 'Correo', 'Dirección', 'Teléfono', 'Sitio Web', 'Empresa']
    tabla_user.add_row([
        user['id'], user['name'], user['username'], user['email'],
        user['address'], user['phone'], user['website'], user['company']
    ])
    print(tabla_user)


def crear_user():
    """Solicita los datos requeridos y crea un usuario."""
    datos = _solicitar_datos_user()
    post_users(*datos)


def actualizar_user():
    """Solicita los datos de un usuario y actualiza sus campos."""
    user_id = _solicitar_id_user()
    datos = _solicitar_datos_user()
    update_user(user_id, *datos)


def eliminar_user():
    """Solicita el ID de un usuario y lo elimina."""
    user_id = _solicitar_id_user()
    delete_user(user_id)
