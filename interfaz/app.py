import sys
from PyQt6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout,
    QLineEdit, QPushButton, QLabel, QTableWidget, QTableWidgetItem
)

from logica.inventario import Inventario


class App(QWidget):
    def __init__(self):
        super().__init__()

        self.inventario = Inventario()

        self.setWindowTitle("Inventario")
        self.resize(300, 200)

        layout = QVBoxLayout()

        # Inputs
        self.input_nombre = QLineEdit()
        self.input_nombre.setPlaceholderText("Nombre")

        self.input_precio = QLineEdit()
        self.input_precio.setPlaceholderText("Precio")

        self.input_cantidad = QLineEdit()
        self.input_cantidad.setPlaceholderText("Cantidad")

        # Botón
        self.boton = QPushButton("Agregar producto")
        self.boton.clicked.connect(self.agregar_producto)

        # Mensaje
        self.label = QLabel("")

        # Tablas
        self.tabla = QTableWidget()
        self.tabla.setColumnCount(3)
        self.tabla.setHorizontalHeaderLabels(["Nombre", "Precio", "Cantidad"])

        # Eliminar datos tabla:
        self.boton_eliminar = QPushButton("Eliminar producto")
        self.boton_eliminar.clicked.connect(self.eliminar_producto)

        # Editar datos tabla:
        self.boton_editar = QPushButton("Editar producto")
        self.boton_editar.clicked.connect(self.editar_producto)

        # Agregar al layout
        layout.addWidget(self.input_nombre)
        layout.addWidget(self.input_precio)
        layout.addWidget(self.input_cantidad)
        layout.addWidget(self.boton)
        layout.addWidget(self.label)
        layout.addWidget(self.tabla)
        layout.addWidget(self.boton_eliminar)
        layout.addWidget(self.boton_editar)

        self.setLayout(layout)

    def agregar_producto(self):
        nombre = self.input_nombre.text()
        precio = float(self.input_precio.text())
        cantidad = int(self.input_cantidad.text())

        if hasattr(self, 'fila_editar'):
            # Editar producto existente
            self.inventario.productos[self.fila_editar].nombre = nombre
            self.inventario.productos[self.fila_editar].precio = precio
            self.inventario.productos[self.fila_editar].cantidad = cantidad

            del self.fila_editar
            self.label.setText("Producto actualizado")
        else:
            # Crear nuevo
            self.inventario.agregar_producto(nombre, precio, cantidad)
            self.label.setText("Producto agregado")

        self.actualizar_tabla()

        self.input_nombre.clear()
        self.input_precio.clear()
        self.input_cantidad.clear()

    def actualizar_tabla(self):
        productos = self.inventario.obtener_productos()

        self.tabla.setRowCount(len(productos))

        for fila, producto in enumerate(productos):
            self.tabla.setItem(fila, 0, QTableWidgetItem(producto.nombre))
            self.tabla.setItem(fila, 1, QTableWidgetItem(str(producto.precio)))
            self.tabla.setItem(
                fila, 2, QTableWidgetItem(str(producto.cantidad)))

    def eliminar_producto(self):
        fila = self.tabla.currentRow()

        if fila >= 0:
            self.inventario.eliminar_producto(fila)
            self.actualizar_tabla()
            self.label.setText("Producto eliminado")
        else:
            self.label.setText("Selecciona un producto")

    def editar_producto(self):
        fila = self.tabla.currentRow()

        if fila >= 0:
            producto = self.inventario.productos[fila]

            # Cargar datos en inputs
            self.input_nombre.setText(producto.nombre)
            self.input_precio.setText(str(producto.precio))
            self.input_cantidad.setText(str(producto.cantidad))

            # Guardar índice temporal
            self.fila_editar = fila

            self.label.setText("Editando producto...")
        else:
            self.label.setText("Selecciona un producto")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    ventana = App()
    ventana.show()
    sys.exit(app.exec())
