from conexion import conectar

class Compra:

    def registrar_compra(self, gmail):
        conexion = conectar()
        cursor = conexion.cursor()

        sql = """
        INSERT INTO historial_compras (gmail_usuario, fecha_compra)
        VALUES (%s, CURRENT_DATE)
        RETURNING id_compra
        """

        cursor.execute(sql, (gmail,))
        id_compra = cursor.fetchone()[0]

        conexion.commit()
        print(f"Compra registrada con ID: {id_compra}")

        cursor.close()
        conexion.close()