from modelo.producto import Producto


class Inventario:
    def __init__(self):
        self.productos = []

    def agregar_producto(self, nombre, precio, cantidad):
        producto = Producto(nombre, precio, cantidad)
        self.productos.append(producto)
        print("Producto agregado")

    def listar_productos(self):
        if not self.productos:
            print("No hay productos")
        for i, p in enumerate(self.productos):
            print(i, p)

    def eliminar_producto(self, indice):
        if 0 <= indice < len(self.productos):
            eliminado = self.productos.pop(indice)
            print(f"{eliminado.nombre} eliminado")
        else:
            print("Índice inválido")

    def obtener_productos(self):
        return self.productos
