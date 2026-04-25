from conexion import conectar

class Usuario:

    def registrar(self, gmail, nombres,apellidos,fecha_nacimiento, contraseña,direccion, id_rol):
        conexion = conectar()
        cursor = conexion.cursor()

        sql = """
        INSERT INTO usuarios (gmail, nombres, apellidos,fecha_nacimiento, contrasena,direccion, id_rol)
        VALUES (%s, %s, %s, %s, %s,%s,%s)
        """

        cursor.execute(sql, (gmail, nombres, apellidos,fecha_nacimiento, contraseña,direccion, id_rol))
        conexion.commit()

        print("Usuario registrado correctamente")

        cursor.close()
        conexion.close()

    def login(self, gmail, contraseña):
        conexion = conectar()
        cursor = conexion.cursor()

        sql = """
        SELECT nombres, id_rol FROM usuarios
        WHERE gmail = %s AND contrasena = %s
        """

        cursor.execute(sql, (gmail, contraseña))
        usuario = cursor.fetchone()

        cursor.close()
        conexion.close()

        return usuario