import requests

def generar_informe_organizacional():
    # Fase 1
    # URL de la API REST seleccionada
    url = "https://jsonplaceholder.typicode.com/users"

    try:
        # Fase 2
        # Petición HTTP GET
        print("Conectando al servicio web...\n")
        respuesta = requests.get(url)
        respuesta.raise_for_status()

        # Decodificación de JSON a Lista de Diccionarios
        datos_crudos = respuesta.json()

        # Fase 3
        # Procesamiento e Inteligencia Organizacional
        print("-" * 45)
        print("          INFORME GERENCIAL          ")
        print("-" * 45)
        
        # iterar sobre los datos para descartar los irrelevantes
        for usuario in datos_crudos:
            # Extraer solo los datos de valor (nombre y empresa)
            nombre_completo = usuario.get('name')
            nombre_empresa = usuario.get('company', {}).get('name')

            # Mostrar el informe
            print(f"Nombre: {nombre_completo}")
            print(f"Empresa: {nombre_empresa}")
            print("-" * 45)

    except requests.exceptions.RequestException as e:
        print(f"Error de red: No se pudo establecer la conexión con la API. Detalles: {e}")

if __name__ == "__main__":
    generar_informe_organizacional()