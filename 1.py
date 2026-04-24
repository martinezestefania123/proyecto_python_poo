productos = []
total_ventas = 0

def mostrar_menu():
    print("\nTIENDA DE ROPA")
    print("1. Agregar producto")
    print("2. Ver productos")
    print("3. Vender producto")
    print("4. Ver total")
    print("5. Salir")
def agregar_producto():
    nombre = input("Nombre del producto: ")
    precio = float(input("Precio: "))
    cantidad = int(input("Cantidad: "))

    producto = {
        "nombre": nombre,
        "precio": precio,
        "cantidad": cantidad
    }

    productos.append(producto)
    print("Producto agregado")
def ver_productos():
    if not productos:
        print("No hay productos")
        return

    for i, producto in enumerate(productos):
        print(f"{i+1}. {producto['nombre']} - ${producto['precio']} - Stock: {producto['cantidad']}") #se hacen 


while True:#la funcion mientras que o while funcionando para que mientras la variable mostra_menu sea correcta o este en esa pantalla va a
    mostrar_menu()#la variable mostra_menu se hace al final ya que si se pone al principio como no se ha asignado la variable, va a dar error
    opcion = input("Seleccione una opción: ") #variable opcion para ingresar valores y determinar cual opcion queremos

    if opcion == "1":
        agregar_producto()
    elif opcion == "2":
        ver_productos()
    elif opcion == "3":
        vender_producto()
    elif opcion == "4":
        ver_total()
    elif opcion == "5":
        print("Saliendo del sistema...")
        break
    else:
        print("Opción inválida")            
