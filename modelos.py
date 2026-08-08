from datetime import datetime


# Clase Usuario
class Usuario:

    def __init__(self, nombre):
        self.__nombre = nombre

    @property
    def nombre(self):
        return self.__nombre


# Clase Prestamo
class Prestamo:

    def __init__(self, usuario):
        fecha = datetime.now().strftime("%d/%m/%Y")

        # Tupla inmutable con usuario y fecha
        self.__datos = (usuario.nombre, fecha)

    @property
    def usuario(self):
        return self.__datos[0]

    @property
    def fecha(self):
        return self.__datos[1]

    def mostrar(self):
        return self.__datos


# Clase Equipo
class Equipo:

    def __init__(self, nombre):
        self.__nombre = nombre
        self.__disponible = True
        self.__prestamos = []

    @property
    def nombre(self):
        return self.__nombre

    @property
    def disponible(self):
        return self.__disponible

    def prestar(self, usuario):
        if not self.__disponible:
            return None

        prestamo = Prestamo(usuario)

        self.__prestamos.append(prestamo)
        self.__disponible = False

        return prestamo

    def devolver(self):
        if self.__disponible:
            return False

        self.__disponible = True
        return True

    def obtener_historial(self):
        return self.__prestamos