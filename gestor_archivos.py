# Rubén HJ y Gerardo JL
"""
Modulo encargado de acceso a disco (lectura y escritura de CSV y copia de datos binarios).
"""
import csv

import os

ruta_csv = "docs/inventario.csv"

def inicializar():
    pass

def leer_csv():
    with open(ruta_csv, newline='', encoding='utf-8') as archivo:
        lector = csv.DictReader(archivo)
        for fila in lector:
            print(fila)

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

leer_csv()