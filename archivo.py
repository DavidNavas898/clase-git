import operaciones
 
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
 
def main():
    print("\n Bienvenido al Gestor de Registros")
    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ").strip()
 
        if opcion == "1":
            operaciones.agregar_registro()
        elif opcion == "2":
            operaciones.eliminar_registro()
        elif opcion == "3":
            operaciones.modificar_registro()
        elif opcion == "4":
            operaciones.ver_registros()
        elif opcion == "5":
            print("\n Hasta luego!\n")
            break
        else:
            print(" Opción inválida. Intente de nuevo.")
 
if __name__ == "__main__":
    main()