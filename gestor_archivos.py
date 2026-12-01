# Rubén HJ y Gerardo JL
"""
Modulo encargado de acceso a disco (lectura y escritura de CSV y copia de datos binarios).
"""
import csv
import modelos
import os

ruta_csv = "docs/inventario.csv"

# Lee el csv completo como una lista de diccionarios (lista de filas)
def leer_csv():
    datos = []
    with open(ruta_csv, newline='', encoding='utf-8') as archivo:
        lector = csv.DictReader(archivo)
        for fila in lector:
            equipo = modelos.Equipo(fila["id_equipo"], fila["tipo"], fila["marca"], fila["modelo"], fila["num_serie"], fila["aula"], fila["estado"],
                fila["fecha_alta"], fila["responsable"], fila["ruta_foto"], fila["notas"])
            datos.append(equipo)
    return datos

def inicializar():
    pass

# Lee una fila del csv
def leer_fila(fila) -> modelos.Equipo:
    return leer_csv()[fila]

# Devuelve el equipo que tenga la ID proporcionada
def equipo_por_id(id):
    for fila in leer_csv():
        if fila["id_equipo"] == id:
            return fila

def escribir_csv(equipos: list[modelos.Equipo]):

    campos = ["id_equipo",
            "tipo",
            "marca",
            "modelo",
            "num_serie",
            "aula",
            "estado",
            "fecha_alta",
            "responsable",
            "ruta_foto",
            "notas"]

    with open(ruta_csv, "w", encoding="utf-8", newline="") as archivo:
        escritor = csv.DictWriter(archivo, fieldnames=campos)
        escritor.writeheader()              # escribe la cabecera
        for equipo in equipos:
            datos = {
                "id_equipo": equipo.idequipo,
                "tipo": equipo.tipo,
                "marca": equipo.marca,
                "modelo": equipo.modelo,
                "num_serie": equipo.num_serie,
                "aula": equipo.aula,
                "estado": equipo.estado,
                "fecha_alta": equipo.fecha_alta,
                "responsable": equipo.responsable,
                "ruta_foto": equipo.ruta_foto,
                "notas": equipo.notas,
            }
            escritor.writerow(datos)

def copiar_imagen_binaria(a,b):
    return a

def imagen_leer(ruta):
    pass
