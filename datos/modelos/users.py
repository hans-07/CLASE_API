from datos.model_base import BaseModel
from peewee import AutoField, CharField, ForeignKeyField


class User(BaseModel):
    id = AutoField()
    name = CharField(max_length=100)
    username = CharField(max_length=100)
    email = CharField(max_length=255)
    address = ForeignKeyField(index= True)
    phone = CharField(max_length=255)
    website = CharField(max_length=255)

    class Meta:
        table_name = 'users'