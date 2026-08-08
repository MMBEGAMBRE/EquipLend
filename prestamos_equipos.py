from modelos import Equipo, Usuario


# SISTEMA DE PRÉSTAMOS DE EQUIPOS


# Diccionario principal del inventario.
# Cada equipo está asociado a un objeto de la clase Equipo.

equipos = {
    "Portatil Lenovo": Equipo("Portatil Lenovo"),
    "Portatil HP": Equipo("Portatil HP"),
    "Computador Dell": Equipo("Computador Dell")
}


# Función para mostrar todos los equipos y su estado actual

def mostrar_equipos():

    print("\n INVENTARIO DE EQUIPOS ")

    for nombre, equipo in equipos.items():

        if equipo.disponible:
            estado = "Disponible"
        else:
            estado = "Prestado"

        print(f"Equipo: {nombre}")
        print(f"Estado: {estado}")


# Función para registrar un nuevo préstamo

def registrar_prestamo():

    print("\n REGISTRAR PRÉSTAMO ")

    # Mostrar los equipos antes de solicitar el préstamo
    mostrar_equipos()

    # Solicitar el nombre exacto del equipo
    nombre_equipo = input(
        "\nIngrese el nombre exacto del equipo: "
    ).strip()

    # Verificar que el equipo exista
    if nombre_equipo not in equipos:
        print("Error: el equipo no existe en el inventario.")
        return

    equipo = equipos[nombre_equipo]

    # Verificar que el equipo esté disponible
    if not equipo.disponible:
        print("Error: el equipo se encuentra actualmente prestado.")
        return

    # Solicitar el nombre del usuario
    nombre_usuario = input(
        "Ingrese el nombre del usuario: "
    ).strip()

    # Validar que se haya ingresado un usuario
    if not nombre_usuario:
        print("Error: el nombre del usuario no puede estar vacío.")
        return

    # Crear el objeto Usuario
    usuario = Usuario(nombre_usuario)

    # Registrar el préstamo mediante el método de Equipo
    prestamo = equipo.prestar(usuario)

    # Mostrar confirmación
    if prestamo:

        print("\nPréstamo registrado correctamente.")
        print(f"Equipo: {nombre_equipo}")
        print(f"Usuario: {prestamo.usuario}")
        print(f"Fecha: {prestamo.fecha}")


# Función para devolver un equipo

def devolver_equipo():

    print("\n DEVOLVER EQUIPO ")

    # Solicitar el nombre exacto del equipo
    nombre_equipo = input(
        "Ingrese el nombre exacto del equipo: "
    ).strip()

    # Verificar que el equipo exista
    if nombre_equipo not in equipos:
        print("Error: el equipo no existe en el inventario.")
        return

    equipo = equipos[nombre_equipo]

    # Verificar que el equipo esté actualmente prestado
    if equipo.disponible:
        print("Error: el equipo ya se encuentra disponible.")
        return

    # Devolver el equipo mediante el método de la clase
    equipo.devolver()

    # Mostrar confirmación
    print(
        f"\nEl equipo '{nombre_equipo}' "
        "ha sido devuelto correctamente."
    )


# Función para mostrar el historial completo de préstamos

def ver_historial():

    print("\n HISTORIAL DE PRÉSTAMOS")

    # Recorrer todos los equipos del inventario
    for nombre, equipo in equipos.items():

        print(f"\nEquipo: {nombre}")

        # Obtener el historial mediante el método de Equipo
        historial = equipo.obtener_historial()

        # Verificar si el equipo tiene préstamos registrados
        if historial:

            for prestamo in historial:

                print(f"  Usuario: {prestamo.usuario}")
                print(f"  Fecha: {prestamo.fecha}")

        else:
            print("  Sin préstamos registrados.")


# Función para agregar un nuevo equipo al inventario

def agregar_equipo():

    print("\n AGREGAR EQUIPO ")

    # Solicitar el nombre del nuevo equipo
    nombre_equipo = input(
        "Ingrese el nombre del nuevo equipo: "
    ).strip()

    # Validar que el nombre no esté vacío
    if not nombre_equipo:
        print("Error: el nombre del equipo no puede estar vacío.")
        return

    # Verificar que el equipo no exista en el inventario
    if nombre_equipo in equipos:
        print("Error: el equipo ya existe en el inventario.")
        return

    # Crear un nuevo objeto Equipo
    equipos[nombre_equipo] = Equipo(nombre_equipo)

    # Mostrar confirmación
    print(
        f"\nEl equipo '{nombre_equipo}' "
        "ha sido agregado correctamente."
    )