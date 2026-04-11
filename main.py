from logica.inventario import Inventario

inv = Inventario()

while True:
    print("\n1. Agregar producto")
    print("2. Listar productos")
    print("3. Eliminar producto")
    print("4. Salir")

    opcion = input("Seleccione: ")

    if opcion == "1":
        nombre = input("Nombre: ")
        precio = float(input("Precio: "))
        cantidad = int(input("Cantidad: "))
        inv.agregar_producto(nombre, precio, cantidad)

    elif opcion == "2":
        inv.listar_productos()

    elif opcion == "3":
        indice = int(input("Índice a eliminar: "))
        inv.eliminar_producto(indice)

    elif opcion == "4":
        break
