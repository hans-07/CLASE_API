from decouple import config
from peewee import MySQLDatabase


def base_datos():
    return MySQLDatabase(
        config('db', default='api'),
        host=config('host'),
        port=config('port', cast=int),
        user=config('user'),
        password=config('password'),
    )