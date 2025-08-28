import mysql.connector


def crear_tabla(database, user, password, table_name):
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
            cursor.execute(f"""
                CREATE TABLE IF NOT EXISTS {table_name}(
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    nombre VARCHAR(50) NOT NULL,
                    password VARCHAR(255) NOT NULL
                )
            """)
            connection.commit()
            print(f"✅ Tabla '{table_name}' creada correctamente")
    except mysql.connector.Error as error:
        print("❌ Error al crear la tabla:", error)
    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()


def insertar_usuario(database, user, password, table_name, nombre, pwd):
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
            sql = f"INSERT INTO {table_name} (nombre, password) VALUES (%s, %s)"
            cursor.execute(sql, (nombre, pwd))
            connection.commit()
            print("✅ Usuario insertado correctamente")
    except mysql.connector.Error as error:
        print("❌ Error al insertar usuario:", error)
    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()
