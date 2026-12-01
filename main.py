
"""
PROYECTO TIC II - SGITI
Sistema de Gestión e Inventario Tecnológico

Archivo principal: main.py
Autor: Alumno de 2º de Bachillerato
"""

import os
from datetime import datetime

# Importamos nuestros módulos propios
from modelos import Equipo
import gestor_archivos


# --------------------------------------------------
# FUNCIONES PRINCIPALES
# --------------------------------------------------

def registrar_equipo(equipos):
    """Registra un nuevo equipo en el inventario."""

    print("\n--- REGISTRAR NUEVO EQUIPO ---")

    identificador = input("Introduce el ID del equipo: ")

    # Comprobamos que el ID no esté repetido
    for equipo in equipos:
        if equipo.idequipo == identificador:
            print("Error: Ya existe un equipo con ese ID.")
            return

    tipo = input("Tipo de equipo (ordenador, proyector, impresora 3D): ")
    aula = input("Aula donde se encuentra: ")
    estado = input("Estado (funcionando, averiado o en reparación): ")

    # Registramos automáticamente la fecha actual
    fecha = datetime.now().strftime("%d/%m/%Y %H:%M:%S")

    ruta_foto = input("Ruta de la fotografía (opcional): ")

    # Copiamos la fotografía a nuestra carpeta
    if ruta_foto:
        nombre_foto = identificador + os.path.splitext(ruta_foto)[1]
        ruta_foto = gestor_archivos.copiar_imagen_binaria(
            ruta_foto, nombre_foto
        )

        if ruta_foto is None:
            ruta_foto = ""

    # Creamos el objeto Equipo
    nuevo_equipo = Equipo(
        identificador, tipo, aula, estado, fecha, ruta_foto
    )

    equipos.append(nuevo_equipo)

    # Guardamos los cambios
    guardar_inventario(equipos)

    print("\nEquipo registrado correctamente.")


def mostrar_equipos(equipos):
    """Muestra todos los equipos registrados."""

    print("\n--- INVENTARIO TECNOLÓGICO ---")

    if not equipos:
        print("No hay equipos registrados.")
        return

    for equipo in equipos:
        print("------------------------------")
        print(equipo)


def buscar_equipo(equipos):
    """Busca un equipo utilizando su identificador."""

    print("\n--- BUSCAR EQUIPO ---")

    identificador = input("Introduce el ID que deseas buscar: ")

    for equipo in equipos:
        if equipo.idequipo == identificador:
            print("\nEquipo encontrado:")
            print(equipo)
            return

    print("No se ha encontrado ningún equipo con ese ID.")


def modificar_estado(equipos):
    """Permite modificar el estado de un equipo."""

    print("\n--- MODIFICAR ESTADO ---")

    identificador = input("Introduce el ID del equipo: ")

    for equipo in equipos:
        if equipo.idequipo == identificador:

            print("Estado actual:", equipo.estado)

            nuevo_estado = input("Introduce el nuevo estado: ")

            equipo.estado = nuevo_estado

            # Actualizamos la fecha de modificación
            equipo.fecha_alta = datetime.now().strftime(
                "%d/%m/%Y %H:%M:%S"
            )

            guardar_inventario(equipos)

            print("Estado actualizado correctamente.")
            return

    print("No se ha encontrado el equipo.")


def eliminar_equipo(equipos):
    """Elimina un equipo del inventario."""

    print("\n--- ELIMINAR EQUIPO ---")

    identificador = input("Introduce el ID del equipo: ")

    for equipo in equipos:
        if equipo.idequipo == identificador:

            confirmacion = input(
                "¿Seguro que deseas eliminarlo? (s/n): "
            )

            if confirmacion.lower() == "s":
                equipos.remove(equipo)
                guardar_inventario(equipos)
                print("Equipo eliminado correctamente.")
            else:
                print("Operación cancelada.")

            return

    print("No se ha encontrado el equipo.")


def guardar_inventario(equipos):
    """Convierte los objetos en registros y guarda el inventario."""

    registros = []

    for equipo in equipos:
        registros.append({
            "id": equipo.idequipo,
            "tipo": equipo.tipo,
            "aula": equipo.aula,
            "estado": equipo.estado,
            "fecha_alta": equipo.fecha_alta,
            "ruta_foto": equipo.ruta_foto
        })

    gestor_archivos.guardar_equipos(registros)


def cargar_inventario():
    """Carga los datos almacenados en el fichero CSV."""

    registros = gestor_archivos.cargar_equipos()

    equipos = []

    for registro in registros:
        equipo = Equipo(
            registro["id"],
            registro["tipo"],
            registro["aula"],
            registro["estado"],
            registro["fecha_alta"],
            registro["ruta_foto"]
        )

        equipos.append(equipo)

    return equipos


# --------------------------------------------------
# MENÚ PRINCIPAL
# --------------------------------------------------

def menu():
    """Muestra el menú y controla el funcionamiento del programa."""

    # Creamos la carpeta de fotografías si no existe
    gestor_archivos.inicializar()

    # Cargamos los equipos guardados anteriormente
    equipos = gestor_archivos.leer_csv()

    while True:

        print("\n======================================")
        print(" SISTEMA DE GESTIÓN E INVENTARIO")
        print("       TECNOLÓGICO (SGITI)")
        print("======================================")

        print("1. Registrar un equipo")
        print("2. Mostrar todos los equipos")
        print("3. Buscar un equipo")
        print("4. Modificar el estado de un equipo")
        print("5. Eliminar un equipo")
        print("6. Salir")

        print("======================================")

        opcion = input("Selecciona una opción: ")

        if opcion == "1":
            registrar_equipo(equipos)

        elif opcion == "2":
            mostrar_equipos(equipos)

        elif opcion == "3":
            buscar_equipo(equipos)

        elif opcion == "4":
            modificar_estado(equipos)

        elif opcion == "5":
            eliminar_equipo(equipos)

        elif opcion == "6":
            print("\nSaliendo del programa...")
            print("¡Gracias por utilizar SGITI!")
            break

        else:
            print("Opción incorrecta. Inténtalo de nuevo.")


# --------------------------------------------------
# INICIO DEL PROGRAMA
# --------------------------------------------------

if __name__ == "__main__":
    menu()
