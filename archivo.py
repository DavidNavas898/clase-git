registros = {}
contador = 1

def mostrar_menu():
    print("\n" + "="*40)
    print("       GESTOR DE REGISTROS")
    print("="*40)
    print("  1. Agregar registro")
    print("  2. Eliminar registro")
    print("  3. Modificar registro")
    print("  4. Ver todos los registros")
    print("  5. Salir")
    print("="*40)

def ver_registros():
    if not registros:
        print("\n No hay registros disponibles.")
        return
    print("\n--- REGISTROS ---")
    for id_, datos in registros.items():
        print(f"  ID: {id_} | Nombre: {datos['nombre']} | Email: {datos['email']} | Teléfono: {datos['telefono']}")

def agregar_registro():
    global contador
    print("\n--- AGREGAR REGISTRO ---")
    nombre = input("Nombre: ").strip()
    email = input("Email: ").strip()
    telefono = input("Teléfono: ").strip()

    if not nombre:
        print(" El nombre no puede estar vacío.")
        return

    registros[contador] = {
        "nombre": nombre,
        "email": email,
        "telefono": telefono
    }
    print(f" Registro agregado con ID: {contador}")
    contador += 1

def eliminar_registro():
    if not registros:
        print("\n No hay registros para eliminar.")
        return

    ver_registros()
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

def modificar_registro():
    if not registros:
        print("\n No hay registros para modificar.")
        return

    ver_registros()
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

def main():
    print("\n Bienvenido al Gestor de Registros")
    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            agregar_registro()
        elif opcion == "2":
            eliminar_registro()
        elif opcion == "3":
            modificar_registro()
        elif opcion == "4":
            ver_registros()
        elif opcion == "5":
            print("\n Hasta luego!\n")
            break
        else:
            print(" Opción inválida. Intente de nuevo.")

if __name__ == "__main__":
    main()