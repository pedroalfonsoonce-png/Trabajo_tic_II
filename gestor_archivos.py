# Rubén HJ y Gerardo JL
"""
Modulo encargado de acceso a disco (lectura y escritura de CSV y copia de datos binarios).
"""
import csv

import os

ruta_csv = "docs/inventario.csv"

# Lee el csv completo como una lista de diccionarios (lista de filas)
def leer_csv():
    datos = []
    with open(ruta_csv, newline='', encoding='utf-8') as archivo:
        lector = csv.DictReader(archivo)
        for fila in lector:
            datos.append(fila)
    return datos

def inicializar():
    pass

# Lee una fila del csv
def leer_fila(fila):
    return leer_csv()[fila]

# Devuelve el equipo que tenga la ID proporcionada
def equipo_por_id(id):
    for fila in leer_csv():
        if fila["id_equipo"] == id:
            return fila

def escribir_csv(equipo):
    datos = {
        "id_equipo": equipo.id_equipo,
        "tipo": equipo.tipo,
        "marca": equipo.marca,
        "modelo": equipo.modelo,
        "num_serie": equipo.num_serie,
        "aula": equipo.aula,
        "estado": equipo.estado,
        "fecha_alta": equipo.fecha_alta,
        "responsable": equipo.responsable,
        "ruta_foto": equipo.notas
    }
    campos = ["id_equipo",
            "tipo",
            "marca",
            "modelo",
            "num_serie",
            "aula",
            "estado",
            "fecha_alta",
            "responsable",
            "ruta_foto"]
    escritor = csv.DictWriter(ruta_csv, fieldnames=campos)
    escritor.writerows(datos)

def imagen_leer(ruta):
    pass

datos = leer_csv()
print(equipo_por_id("EQ-003"))