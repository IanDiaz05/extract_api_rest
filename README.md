# Cliente REST de Extracción de datos JSON

Este proyecto consiste en un script de Python que consume una API REST externa, procesa datos en formato JSON y genera un informe simple de estos datos. El objetivo es demostrar la **interoperabilidad** entre sistemas y el uso de **interfaces de programación de red de alto nivel**.

## Descripción del Proyecto

El script actúa como un cliente que se conecta al endpoint de usuarios de [JSONPlaceholder](https://jsonplaceholder.typicode.com/), extrae la colección de datos de la red, los decodifica a una lista de Python y realiza un proceso de limpieza de datos para mostrar información requerida:
* Nombre completo del colaborador.
* Nombre de la empresa donde labora.

## Tecnologías Utilizadas

* **Lenguaje:** Python 3.x
* **Librería:** `requests` (Abstracción de peticiones HTTP)
* **Formato de Datos:** JSON

## Requisitos Previos

Es necesario contar con Python instalado y la librería `requests`. Puedes instalar la dependencia ejecutando:

```sh
pip install requests
```

## 📦 Instalación y Uso

1.  **Clonar el repositorio:**
    ```sh
    git clone https://github.com/iandiaz05/extract_api_rest.git
    cd extract_api_rest
    ```

2.  **Ejecutar el script:**
    ```sh
    python3 cliente_api.py
    ```

## Ejemplo de Salida (Output)

Al ejecutar el programa, verás un informe limpio en la consola similar a este:

```text
---------------------------------------------
          INFORME GERENCIAL          
---------------------------------------------
Nombre: Leanne Graham
Empresa: Romaguera-Crona
---------------------------------------------
Nombre: Ervin Howell
Empresa: Deckow-Crist
---------------------------------------------
```
