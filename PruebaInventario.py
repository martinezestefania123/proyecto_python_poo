from LogicaInventario import Inventario

inv = Inventario()

while True:
    print("\n1. Agregar producto")
    print("2. Listar productos")
    print("3. Eliminar producto")
    print("4. Salir")

    opcion = input("Seleccione: ")

    if opcion == "1":
        nombre = input("Nombre: ")
        descripcion = input("Descripción: ")
        categoria = input("Categoría: ")
        talla = input("Talla: ")
        marca = input("Marca: ")
        precio = float(input("Precio: "))

        inv.agregar_producto(nombre, descripcion, categoria, talla, marca, precio)

    elif opcion == "2":
        inv.listar_productos()

    elif opcion == "3":
        id_producto = int(input("ID del producto a eliminar: "))
        inv.eliminar_producto(id_producto)

    elif opcion == "4":
        print("Saliendo...")
        break