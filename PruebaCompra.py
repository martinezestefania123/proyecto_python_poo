from LogicaCompra import Compra

compra = Compra()

while True:
    print("\n1. Registrar compra")
    print("2. Salir")

    opcion = input("Seleccione: ")

    if opcion == "1":
        gmail = input("Correo del usuario: ")
        compra.registrar_compra(gmail)

    elif opcion == "2":
        print("Saliendo...")
        break