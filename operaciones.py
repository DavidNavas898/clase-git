import datos

def ver_registros():
    if not datos.registros:
        print("\n No hay registros disponibles.")
        return
    print("\n--- REGISTROS ---")
    for id_, d in datos.registros.items():
        print(f"  ID: {id_} | Nombre: {d['nombre']} | Email: {d['email']} | Teléfono: {d['telefono']}")

def agregar_registro():
    print("\n--- AGREGAR REGISTRO ---")
    nombre = input("Nombre: ").strip()
    email = input("Email: ").strip()
    telefono = input("Teléfono: ").strip()

    if not nombre:
        print(" El nombre no puede estar vacío.")
        return

    datos.registros[datos.contador] = {
        "nombre": nombre,
        "email": email,
        "telefono": telefono
    }
    print(f" Registro agregado con ID: {datos.contador}")
    datos.contador += 1

def eliminar_registro():
    if not datos.registros:
        print("\n No hay registros para eliminar.")
        return

    ver_registros()
    print("\n--- ELIMINAR REGISTRO ---")
    try:
        id_ = int(input("Ingrese el ID a eliminar: "))
        if id_ in datos.registros:
            confirm = input(f"¿Eliminar '{datos.registros[id_]['nombre']}'? (s/n): ").strip().lower()
            if confirm == 's':
                del datos.registros[id_]
                print(" Registro eliminado.")
            else:
                print(" Operación cancelada.")
        else:
            print(" ID no encontrado.")
    except ValueError:
        print(" ID inválido.")

def modificar_registro():
    if not datos.registros:
        print("\n No hay registros para modificar.")
        return

    ver_registros()
    print("\n--- MODIFICAR REGISTRO ---")
    try:
        id_ = int(input("Ingrese el ID a modificar: "))
        if id_ in datos.registros:
            print(f"Editando: {datos.registros[id_]}")
            print("(Deja en blanco para mantener el valor actual)")

            nombre = input(f"Nuevo nombre [{datos.registros[id_]['nombre']}]: ").strip()
            email = input(f"Nuevo email [{datos.registros[id_]['email']}]: ").strip()
            telefono = input(f"Nuevo teléfono [{datos.registros[id_]['telefono']}]: ").strip()

            if nombre:
                datos.registros[id_]['nombre'] = nombre
            if email:
                datos.registros[id_]['email'] = email
            if telefono:
                datos.registros[id_]['telefono'] = telefono

            print(" Registro actualizado.")
        else:
            print(" ID no encontrado.")
    except ValueError:
        print(" ID inválido.")