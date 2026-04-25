from conexion import conectar

class Inventario:

    def agregar_producto(self, nombre, descripcion, categoria, talla, marca, precio):
        conexion = conectar()
        cursor = conexion.cursor()

        sql = """
        INSERT INTO productos 
        (nombre_producto, descripcion, categoria, talla, marca, precio)
        VALUES (%s, %s, %s, %s, %s, %s)
        """

        cursor.execute(sql, (nombre, descripcion, categoria, talla, marca, precio))
        conexion.commit()

        print("Producto agregado correctamente")

        cursor.close()
        conexion.close()


    def listar_productos(self):
        conexion = conectar()
        cursor = conexion.cursor()

        cursor.execute("SELECT * FROM productos")
        productos = cursor.fetchall()

        for p in productos:
            print(f"""
ID: {p[0]}
Nombre: {p[1]}
Descripción: {p[2]}
Categoría: {p[3]}
Talla: {p[4]}
Marca: {p[5]}
Precio: {p[6]}
------------------------
""")

        cursor.close()
        conexion.close()


    def eliminar_producto(self, id_producto):
        conexion = conectar()
        cursor = conexion.cursor()

        cursor.execute(
            "DELETE FROM productos WHERE id_producto = %s",
            (id_producto,)
        )

        conexion.commit()
        print("Producto eliminado")

        cursor.close()
        conexion.close()