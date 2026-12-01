# Trabajo_tic_II
Trabajo de GitHub

# 💻 SGITI – Sistema de Gestión e Inventario Tecnológico

**Proyecto de Programación en Python | TIC II – 2º de Bachillerato**

## 📌 Descripción del proyecto

SGITI (Sistema de Gestión e Inventario Tecnológico) es una aplicación desarrollada en Python cuyo objetivo es facilitar la gestión y el control del inventario tecnológico de un centro educativo.

El programa permite organizar y administrar información sobre los diferentes equipos tecnológicos del instituto, como ordenadores, proyectores e impresoras 3D, almacenando sus datos y fotografías de forma estructurada.

El proyecto está desarrollado mediante una arquitectura modular, separando las diferentes funcionalidades en varios archivos Python para conseguir un código más organizado, reutilizable y fácil de mantener.

## 🎯 Objetivos

- Gestionar un inventario de equipos tecnológicos.
- Registrar información de cada dispositivo.
- Almacenar y consultar los datos mediante archivos CSV.
- Gestionar fotografías de los equipos utilizando archivos binarios.
- Aplicar la programación modular mediante módulos propios.
- Utilizar bibliotecas estándar de Python.
- Implementar un menú interactivo en consola.
- Aplicar buenas prácticas de programación y control de errores.

## 🛠️ Tecnologías utilizadas

| Tecnología | Utilidad |
|---|---|
| Python | Lenguaje principal del proyecto. |
| `os` | Gestión de directorios y rutas de archivos. |
| `csv` | Almacenamiento y lectura de los datos. |
| `datetime` | Registro de fechas y horas. |
| `open()` | Lectura y escritura de archivos. |

## 📁 Estructura del proyecto

El proyecto está organizado en diferentes módulos:

```text
SGITI/
│
├── main.py
├── modelos.py
├── gestor_archivos.py
│
├── datos/
│   └── inventario.csv
│
├── imagenes_equipos/
│   └── fotografías de los dispositivos
│
└── README.md
```

### Explicación de los módulos

**1. `main.py` – Programa principal**

Es el punto de entrada de la aplicación. Se encarga de mostrar el menú interactivo, gestionar las opciones seleccionadas por el usuario y conectar los diferentes módulos.

**2. `modelos.py` – Modelos de datos**

Contiene las estructuras de datos y la clase `Equipo`, que representa cada dispositivo del inventario.

Cada equipo puede almacenar información como:

- ID del dispositivo.
- Aula o ubicación.
- Estado del equipo.
- Fecha de alta.
- Ruta de la fotografía.

**3. `gestor_archivos.py` – Gestión de archivos**

Contiene las funciones necesarias para guardar, consultar y modificar la información del inventario.

También gestiona las fotografías mediante lectura y escritura binaria (`rb` y `wb`).

## ⚙️ Funcionamiento

La aplicación está diseñada para funcionar desde una terminal mediante un menú interactivo.

El sistema permite gestionar los equipos tecnológicos y almacenar su información para mantener actualizado el inventario del centro educativo.

Los datos se guardan en archivos CSV, mientras que las fotografías se almacenan en una carpeta independiente.

## 📚 Conceptos de programación aplicados

Durante el desarrollo del proyecto se trabajan los siguientes conceptos:

- **Programación modular:** división del programa en diferentes archivos.
- **Programación orientada a objetos:** utilización de clases y objetos.
- **Gestión de ficheros:** lectura y escritura de archivos de texto.
- **Archivos binarios:** manipulación de imágenes.
- **Bibliotecas estándar:** utilización de `os`, `csv` y `datetime`.
- **Control de excepciones:** gestión de errores mediante `try/except`.
- **Documentación:** utilización de comentarios y docstrings.
- **Estilo PEP 8:** organización y legibilidad del código.

## 🚀 Ejecución del programa

Para ejecutar la aplicación, es necesario tener Python instalado.

1. Clonar el repositorio:

```bash
git clone URL_DEL_REPOSITORIO
```

2. Entrar en la carpeta del proyecto:

```bash
cd SGITI
```

3. Ejecutar el programa principal:

```bash
python main.py
```

## 📋 Pruebas y documentación

El proyecto incluye como entregables:

- Código fuente de los módulos Python.
- Archivos CSV con datos de prueba.
- Fotografías para comprobar el funcionamiento del almacenamiento binario.
- Diagrama de flujo del programa.
- Diagrama de relación e importación entre módulos.

## 👨‍💻 Autor

Proyecto realizado para la asignatura de **TIC II – 2º de Bachillerato**.

**Nombre:** Gerardo Jiménez, Pedro Lara, Samuel Rosales, Paco Espartero, Rubén Hueltes, Alfonso Medina

**Curso:** 2º de Bachillerato

**Centro:** Alfonso XI

---

⭐ *SGITI – Organizando y digitalizando el inventario tecnológico del centro educativo.*
