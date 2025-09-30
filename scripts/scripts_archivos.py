import pandas as pd


def leer_archivo(ruta_archivo):
    """
    Lee un archivo CSV y devuelve un DataFrame de pandas.

    Parámetros:
    ruta_archivo (str): La ruta al archivo CSV.

    Retorna:
    pd.DataFrame: Un DataFrame que contiene los datos del archivo CSV.
    """

    df = pd.read_csv(ruta_archivo)
    df = df[df["monto"] > 0]  # Filtrar montos mayores a 0
    return df


def escribi_archivo(df, nombre_archivo):
    """
    Escribe un DataFrame de pandas a un archivo CSV.

    Parámetros:
    df (pd.DataFrame): El DataFrame que se va a escribir.
    ruta_salida (str): La ruta donde se guardará el archivo CSV.
    """

    ruta_salida = f"../utils/{nombre_archivo}.csv"
    df.to_csv(ruta_salida, index=False, encoding="utf-8")


def cruce_archivos(df1, df2, clave):
    """
    Realiza un cruce (merge) entre dos DataFrames de pandas basado en una clave común.

    Parámetros:
    df1 (pd.DataFrame): El primer DataFrame.
    df2 (pd.DataFrame): El segundo DataFrame.
    clave (str): La columna común en ambos DataFrames para realizar el cruce.

    Retorna:
    pd.DataFrame: Un nuevo DataFrame que resulta del cruce de los dos DataFrames originales.
    """

    df_cruzado = pd.merge(df1, df2, on=clave, how="inner")
    return df_cruzado
