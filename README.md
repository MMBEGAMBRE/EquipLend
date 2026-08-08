# SISTEMA DE PRÉSTAMOS DE EQUIPOS

## Proyecto Integrador - Python

**Aprendiz:** Maileth Begambre  
**Programa:** Análisis y Desarrollo de Software  
**Tecnología:** Python  
**Repositorio:** EquipLend

---

# 1. Descripción del proyecto

El **Sistema de Préstamos de Equipos** es una aplicación desarrollada en Python cuyo propósito es facilitar la gestión de equipos de cómputo dentro de una institución.

El sistema permite llevar un control del inventario, conocer qué equipos se encuentran disponibles o prestados, registrar nuevos préstamos, realizar devoluciones, consultar el historial de préstamos y agregar nuevos equipos.

El proyecto fue desarrollado como actividad integradora para aplicar de manera práctica los conceptos estudiados durante el curso de Python, especialmente:

- Listas.
- Tuplas.
- Diccionarios.
- Funciones.
- Clases y objetos.
- Programación Orientada a Objetos (POO).
- Encapsulación.
- Control de versiones con Git y GitHub.

---

# 2. Objetivo general

Desarrollar una aplicación funcional en Python que permita administrar el préstamo y devolución de equipos de cómputo mediante una estructura organizada, modular y fácil de utilizar.

---

# 3. Objetivos específicos

- Registrar y visualizar los equipos disponibles en el inventario.
- Identificar si un equipo se encuentra disponible o prestado.
- Registrar préstamos asociados a un usuario.
- Registrar la fecha en la que se realiza cada préstamo.
- Impedir que un equipo que ya está prestado sea prestado nuevamente.
- Permitir la devolución de equipos.
- Mantener un historial de los préstamos realizados.
- Permitir agregar nuevos equipos al inventario.
- Aplicar listas, tuplas y diccionarios en la organización de la información.
- Implementar clases y objetos para representar los elementos principales del sistema.
- Aplicar encapsulación para controlar el acceso a los atributos.
- Crear un menú interactivo para facilitar el uso del programa.

---

# 4. Contexto del problema

En una institución educativa o empresarial puede existir una gran cantidad de equipos de cómputo que son utilizados temporalmente por diferentes usuarios.

Cuando el control de estos préstamos se realiza manualmente, pueden presentarse problemas como:

- No saber qué equipo está prestado.
- Registrar dos veces el préstamo del mismo equipo.
- Perder información sobre quién utilizó un equipo.
- No tener un historial organizado.
- Dificultad para actualizar el inventario.

Para solucionar esta situación se desarrolló este sistema, que permite centralizar la información y controlar las principales operaciones relacionadas con los préstamos.


estructura del proyecto
SISTEMA_PRESTAMOS_EQUIPOS/
│
├── README.md
├── menu.py
├── modelos.py
├── prestamos_equipos.py
│
└── evidencias/
    ├── evidencia1.jpeg
    ├── evidencia2.jpeg
    ├── evidencia3.jpeg
    └── evidencia 4.jpeg

---

# 5. Funcionamiento general

El sistema utiliza un menú principal desde el cual el usuario puede seleccionar diferentes operaciones:

```text
SISTEMA DE PRÉSTAMOS DE EQUIPOS 

1. Ver equipos disponibles
2. Registrar préstamo
3. Devolver equipo
4. Ver historial de préstamos
5. Agregar nuevo equipo
6. Salir

#  Evidencias de ejecución

## Evidencia 1 - Registro y funcionamiento del sistema

![Evidencia 1](./evidencias/evidencia1.jpeg)

Esta evidencia muestra la ejecución del sistema y las operaciones realizadas desde la consola.

---

## Evidencia 2 - Préstamo y devolución de equipos

![Evidencia 2](./evidencias/evidencia2.jpeg)

En esta evidencia se observa el funcionamiento relacionado con el registro de préstamos y el cambio de estado de los equipos.

---

## Evidencia 3 - Historial de préstamos

![Evidencia 3](./evidencias/evidencia3.jpeg)

Esta evidencia muestra la consulta del historial de préstamos registrados, incluyendo el usuario y la fecha correspondiente.

---

## Evidencia 4 - Agregar equipos y menú principal

![Evidencia 4](./evidencias/evidencia%204.jpeg)

Esta evidencia muestra el menú interactivo y la funcionalidad para agregar nuevos equipos al inventario.