# CLASE_API: JSONPlaceholder

Aplicación de consola basada en el consumo de API con JSONPALCEHOLDERS. Cada recurso (`posts`, `comments`, `albums`, `photos`, `todos` y `users`) tiene módulos propios para presentación y negocio, con GET de todos, GET por ID, POST, PUT y DELETE.

## Ejecutar

Instala las bibliotecas que utiliza el proyecto:

```bash
python -m pip install -r requirements.txt
```

Inicia la aplicación desde esta carpeta:

```bash
python main.py
```

## Organización

- `auxiliares/`: URLs y opciones del menú principal.
- `negocio/`: funciones HTTP de cada recurso, con `requests` y sus tablas `PrettyTable`.
- `presentación/`: funciones de presentación, validación de entradas y submenús CRUD.

Los campos de entrada se adaptan a cada recurso. `todos.completed` se envía como booleano; `users.address` y `users.company` se envían como objetos anidados.

JSONPlaceholder es una API de demostración: POST, PUT y DELETE entregan respuestas de ejemplo, pero no conservan los cambios.
