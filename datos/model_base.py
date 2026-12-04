from datos.conexion import base_datos
from peewee import Model


class BaseModel(Model):
    class Meta:
        database = base_datos()

