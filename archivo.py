registros = {}
contador = 1

print("\n Bienvenido al Gestor de Registros")

while True:
    print("\n" + "="*40)
    print("       GESTOR DE REGISTROS")
    print("="*40)
    print("  1. Agregar registro")
    print("  2. Eliminar registro")
    print("  3. Modificar registro")
    print("  4. Ver todos los registros")
    print("  5. Salir")
    print("="*40)

    opcion = input("Seleccione una opción: ").strip()

    if opcion == "1":
        print("\n--- AGREGAR REGISTRO ---")
        nombre = input("Nombre: ").strip()
        email = input("Email: ").strip()
        telefono = input("Teléfono: ").strip()

        if not nombre:
            print(" El nombre no puede estar vacío.")
        else:
            registros[contador] = {
                "nombre": nombre,
                "email": email,
                "telefono": telefono
            }
            print(f" Registro agregado con ID: {contador}")
            contador += 1

    elif opcion == "2":
        if not registros:
            print("\n No hay registros para eliminar.")
        else:
            print("\n--- REGISTROS ---")
            for id_, datos in registros.items():
                print(f"  ID: {id_} | Nombre: {datos['nombre']} | Email: {datos['email']} | Teléfono: {datos['telefono']}")

            print("\n--- ELIMINAR REGISTRO ---")
            try:
                id_ = int(input("Ingrese el ID a eliminar: "))
                if id_ in registros:
                    confirm = input(f"¿Eliminar '{registros[id_]['nombre']}'? (s/n): ").strip().lower()
                    if confirm == 's':
                        del registros[id_]
                        print(" Registro eliminado.")
                    else:
                        print(" Operación cancelada.")
                else:
                    print(" ID no encontrado.")
            except ValueError:
                print(" ID inválido.")

    elif opcion == "3":
        if not registros:
            print("\n No hay registros para modificar.")
        else:
            print("\n--- REGISTROS ---")
            for id_, datos in registros.items():
                print(f"  ID: {id_} | Nombre: {datos['nombre']} | Email: {datos['email']} | Teléfono: {datos['telefono']}")

            print("\n--- MODIFICAR REGISTRO ---")
            try:
                id_ = int(input("Ingrese el ID a modificar: "))
                if id_ in registros:
                    print(f"Editando: {registros[id_]}")
                    print("(Deja en blanco para mantener el valor actual)")

                    nombre = input(f"Nuevo nombre [{registros[id_]['nombre']}]: ").strip()
                    email = input(f"Nuevo email [{registros[id_]['email']}]: ").strip()
                    telefono = input(f"Nuevo teléfono [{registros[id_]['telefono']}]: ").strip()

                    if nombre:
                        registros[id_]['nombre'] = nombre
                    if email:
                        registros[id_]['email'] = email
                    if telefono:
                        registros[id_]['telefono'] = telefono

                    print(" Registro actualizado.")
                else:
                    print(" ID no encontrado.")
            except ValueError:
                print(" ID inválido.")

    elif opcion == "4":
        if not registros:
            print("\n No hay registros disponibles.")
        else:
            print("\n--- REGISTROS ---")
            for id_, datos in registros.items():
                print(f"  ID: {id_} | Nombre: {datos['nombre']} | Email: {datos['email']} | Teléfono: {datos['telefono']}")

    elif opcion == "5":
        print("\n Hasta luego!\n")
        break

    else:
        print(" Opción inválida. Intente de nuevo.")


    print ("5 champions")