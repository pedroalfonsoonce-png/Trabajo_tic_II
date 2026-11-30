#Samuel Rosales Valverde y Pedro Lara Baca
"""
Módulo de modelos de datos para el proyecto SGITI.
Define la estructura de los equipos tecnológicos del inventario.
"""

class Equipo:
    #Clase que representa un equipo tecnológico (PC, proyector...)
    def __init__(self, idequipo, tipo, marca, modelo, num_serie, aula, estado,
                fecha_alta, responsable, ruta_foto= "Sin foto", notas= ""):
        self.idequipo = idequipo
        self.tipo = tipo
        self.estado = estado
        self.aula = aula
        self.ruta_foto = ruta_foto
        self.marca = marca
        self.modelo = modelo
        self.num_serie = num_serie
        self.fecha_alta = fecha_alta
        self.responsable = responsable
        self.notas = notas

    def __str__(self):
        return (f"ID: {self.idequipo} | Tipo: {self.tipo} |\n"
                f"Marca: {self.marca} | Modelo: {self.modelo} |\n"
                f"Num_serie: {self.num_serie} | Aula: {self.aula} |\n"
                f"Estado: {self.estado} | Fecha alta: {self.fecha_alta} |\n"
                f"Responsable: {self.responsable} | Ruta foto: {self.ruta_foto} |\n"
                f"Notas: {self.notas} |")

