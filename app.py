from data import crear_tabla, insertar_usuario
from consultas import consultar_usuarios
# 🔑 Pide credenciales solo una vez
database = input("Base de datos: ")
user = input("Usuario: ")
password = input("Contraseña: ")
table_name = input("Nombre de la tabla: ")

# ✅ Crear tabla
crear_tabla(database, user, password, table_name)

# ✅ Insertar usuario
nombre = input("Nombre del usuario: ")
pwd = input("Contraseña del usuario: ")
insertar_usuario(database, user, password, table_name, nombre, pwd)

# ✅ Consultar usuarios
consultar_usuarios(database, user, password, table_name)
