import mysql.connector


def consultar_usuarios(database, user, password, table_name):
    try:
        connection = mysql.connector.connect(
            host="localhost",
            database=database,
            user=user,
            password=password,
            auth_plugin="mysql_native_password"
        )
        if connection.is_connected():
            cursor = connection.cursor()
            cursor.execute(f"SELECT * FROM {table_name}")
            resultados = cursor.fetchall()
            print("📋 Lista de usuarios:")
            for row in resultados:
                print(row)
    except mysql.connector.Error as error:
        print("❌ Error al consultar usuarios:", error)
    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()
