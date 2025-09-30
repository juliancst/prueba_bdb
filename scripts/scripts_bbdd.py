from sqlalchemy import create_engine, text
from obtener_config_bbdd import obtener_configuracion_bd
import pandas as pd


def create_db_engine(user, password, host, port, db_name):
    """
    Crea y retorna un motor de base de datos SQLAlchemy.

    :param user: Nombre de usuario de la base de datos.
    :param password: Contraseña de la base de datos.
    :param host: Dirección del servidor de la base de datos.
    :param port: Puerto de conexión a la base de datos.
    :param db_name: Nombre de la base de datos.
    :return: Motor de base de datos SQLAlchemy.
    """
    connection_string = f"postgresql://{user}:{password}@{host}:{port}/{db_name}"
    engine = create_engine(connection_string)
    return engine


def query_database(engine, query):
    """
    Ejecuta una consulta SQL en la base de datos y retorna los resultados.

    :param engine: Motor de base de datos SQLAlchemy.
    :param query: Consulta SQL a ejecutar.
    :return: Resultados de la consulta.
    """
    with engine.begin() as connection:
        df = pd.read_sql(text(query), connection)
        return df


def get_data():
    """
    Función de ejemplo para obtener datos de la base de datos.
    """

    bd_config = obtener_configuracion_bd("../utils/bd_config.json")
    query = "select * from clientes"
    db_engine = create_db_engine(*bd_config.values())
    data = query_database(db_engine, query)
    return data
