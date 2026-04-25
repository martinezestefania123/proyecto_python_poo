from LogicaUsuario import Usuario

usuario = Usuario()

while True:

    print("\n--- SISTEMA DE USUARIOS ---")
    print("1. Registrarse")
    print("2. Iniciar sesión")
    print("3. Salir")

    opcion = input("Seleccione: ")

    # REGISTRO
    if opcion == "1":
        gmail = input("Correo: ")
        nombres = input("Nombres: ")
        apellidos = input("Apellidos: ")
        fecha_nacimiento = input("Fecha nacimiento (DD/MM/YYYY): ")
        contraseña = input("Contraseña: ")
        direccion = input ("direccion: ")

        # 2 = cliente
        usuario.registrar(gmail, nombres, apellidos,fecha_nacimiento, contraseña, direccion, 2)

    # LOGIN
    elif opcion == "2":
        gmail = input("Correo: ")
        contraseña = input("Contraseña: ")

        datos = usuario.login(gmail, contraseña)

        if datos:
            nombre, rol = datos
            print(f"\nBienvenido {nombre}")

            if rol == 1:
                print("Eres ADMIN")
            else:
                print("Eres CLIENTE")

        else:
            print("Correo o contraseña incorrectos")

    elif opcion == "3":
        print("Saliendo...")
        break