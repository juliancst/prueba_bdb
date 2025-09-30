import json


def obtener_configuracion_bd(ruta_archivo):
    """
    Lee la configuración de la base de datos desde un archivo JSON.

    :param ruta_archivo: Ruta al archivo JSON que contiene la configuración.
    :return: Diccionario con la configuración de la base de datos.
    """
    try:
        with open(ruta_archivo, "r") as archivo:
            config = json.load(archivo)
        return config
    except Exception as e:
        print(f"Error leyendo el archivo de configuración: {e}")
        return None
