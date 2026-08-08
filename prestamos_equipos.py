from datetime import datetime
# SISTEMA DE PRÉSTAMOS DE EQUIPOS


# Diccionario principal del inventario.
# Cada equipo contiene su estado de disponibilidad
# y una lista para almacenar su historial de préstamos.

equipos = {
    "Portatil Lenovo": {
        "disponible": True,
        "prestamos": []
    },
    "Portatil HP": {
        "disponible": True,
        "prestamos": []
    },
    "Computador Dell": {
        "disponible": True,
        "prestamos": []
    }
}


# Función para mostrar todos los equipos y su estado actual

def mostrar_equipos():
    print("\n INVENTARIO DE EQUIPOS")

    for nombre, informacion in equipos.items():

        if informacion["disponible"]:
            estado = "Disponible"
        else:
            estado = "Prestado"

        print(f"Equipo: {nombre}")
        print(f"Estado: {estado}")

# Función para registrar un nuevo préstamo
def registrar_prestamo():
    print("\n REGISTRAR PRÉSTAMO")

    # Mostrar los equipos antes de solicitar el préstamo
    mostrar_equipos()

    # Solicitar el nombre exacto del equipo
    nombre_equipo = input("\nIngrese el nombre exacto del equipo: ")

    # Verificar que el equipo exista
    if nombre_equipo not in equipos:
        print("Error: el equipo no existe en el inventario.")
        return

    # Verificar que el equipo esté disponible
    if not equipos[nombre_equipo]["disponible"]:
        print("Error: el equipo se encuentra actualmente prestado.")
        return

    # Solicitar el nombre del usuario
    usuario = input("Ingrese el nombre del usuario: ")

    # Validar que se haya ingresado un usuario
    if not usuario:
        print("Error: el nombre del usuario no puede estar vacío.")
        return

    # Obtener la fecha actual
    fecha = datetime.now().strftime("%d/%m/%Y")

    # Crear la tupla con los datos del préstamo
    prestamo = (usuario, fecha)

    # Agregar la tupla a la lista de préstamos
    equipos[nombre_equipo]["prestamos"].append(prestamo)

    # Cambiar el estado del equipo a prestado
    equipos[nombre_equipo]["disponible"] = False

    # Mostrar confirmación
    print("\nPréstamo registrado correctamente.")
    print(f"Equipo: {nombre_equipo}")
    print(f"Usuario: {usuario}")
    print(f"Fecha: {fecha}")

# Función para devolver un equipo
def devolver_equipo():
    print("\n DEVOLVER EQUIPO")

    # Solicitar el nombre exacto del equipo
    nombre_equipo = input("Ingrese el nombre exacto del equipo: ")

    # Verificar que el equipo exista
    if nombre_equipo not in equipos:
        print("Error: el equipo no existe en el inventario.")
        return

    # Verificar que el equipo esté actualmente prestado
    if equipos[nombre_equipo]["disponible"]:
        print("Error: el equipo ya se encuentra disponible.")
        return

    # Cambiar el estado del equipo a disponible
    equipos[nombre_equipo]["disponible"] = True

    # Mostrar confirmación
    print(f"\nEl equipo '{nombre_equipo}' ha sido devuelto correctamente.")

    # Función para mostrar el historial completo de préstamos
def ver_historial():
    print("\n HISTORIAL DE PRÉSTAMOS")

    # Recorrer todos los equipos del inventario
    for nombre, informacion in equipos.items():
        print(f"\nEquipo: {nombre}")

        # Verificar si el equipo tiene préstamos registrados
        if informacion["prestamos"]:
            for usuario, fecha in informacion["prestamos"]:
                print(f"  Usuario: {usuario}")
                print(f"  Fecha: {fecha}")
        else:
            print("  Sin préstamos registrados.")




  
