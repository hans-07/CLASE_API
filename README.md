"# CLASE_API" 

Usaremso la API de JsonPlaceholder
- https://jsonplaceholder.typicode.com/#get

#### Crear usuario en la base de datos

CREATE USER IF NOT EXISTS 'api_user'@'localhost' IDENTIFIED BY 'api!Secure';
GRANT ALL PRIVILEGES ON api.* TO 'api_user'@'localhost';

# Intalar librerias pendientes
pip install requests