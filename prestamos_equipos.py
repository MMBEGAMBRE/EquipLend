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


