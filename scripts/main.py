from scripts_bbdd import get_data
from scripts_archivos import leer_archivo, escribi_archivo, cruce_archivos


def main():
    try:
        data_clientes = get_data()
        data_transacciones = leer_archivo("../utils/transacciones.csv")
        cruce_data = cruce_archivos(data_clientes, data_transacciones, "cliente_id")
        escribi_archivo(cruce_data, "movimientos_clientes")
    except Exception as e:
        print(f"Error en la ejecución del script principal: {e}")


if __name__ == "__main__":
    main()
