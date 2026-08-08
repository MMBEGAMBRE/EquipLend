from prestamos_equipos import (
    mostrar_equipos,
    registrar_prestamo,
    devolver_equipo,
    ver_historial,
    agregar_equipo
)


# Función principal del sistema

def menu():

    while True:

        print("\n SISTEMA DE PRÉSTAMOS DE EQUIPOS ")
        print("1. Ver equipos disponibles")
        print("2. Registrar préstamo")
        print("3. Devolver equipo")
        print("4. Ver historial de préstamos")
        print("5. Agregar nuevo equipo")
        print("6. Salir")

        opcion = input("\nSeleccione una opción: ").strip()

        if opcion == "1":

            mostrar_equipos()

        elif opcion == "2":

            registrar_prestamo()

        elif opcion == "3":

            devolver_equipo()

        elif opcion == "4":

            ver_historial()

        elif opcion == "5":

            agregar_equipo()

        elif opcion == "6":

            print(
                "\nGracias por utilizar el "
                "Sistema de Préstamos de Equipos."
            )

            break

        else:

            print(
                "\nError: opción no válida. "
                "Seleccione una opción del 1 al 6."
            )


# Ejecutar el menú cuando se ejecuta este archivo directamente

if __name__ == "__main__":
    menu()