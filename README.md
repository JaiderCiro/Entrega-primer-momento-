# Primer Momento

Guia para preparar y ejecutar el proyecto desde Git Bash en Windows.

## Requisitos

- Git
- Python 3.12
- Git Bash

Puedes comprobar que Git y Python esten disponibles con:

```bash
git --version
python --version
```

## Clonar el proyecto

En Git Bash, reemplaza `<URL-del-repositorio>` por la URL de este repositorio:

```bash
git clone <URL-del-repositorio>
cd Primer-Momento
```

## Crear y activar el entorno virtual

Desde la carpeta del proyecto:

```bash
python -m venv .venv
source .venv/Scripts/activate
```

Cuando el entorno este activo, veras `(.venv)` al inicio de la linea de comandos. Activalo cada vez que abras una nueva terminal para trabajar en el proyecto.

## Instalar las dependencias

Con el entorno virtual activado, instala las librerias indicadas en `requirements.txt`:

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## Ejecutar

Desde la carpeta principal del proyecto y con el entorno activado:

```bash
python src/main.py
```

Actualmente `src/main.py` aun no contiene una implementacion, por lo que el comando no iniciara una aplicacion hasta que se agregue el codigo.

## Desactivar el entorno

Al terminar de trabajar:

```bash
deactivate
```
