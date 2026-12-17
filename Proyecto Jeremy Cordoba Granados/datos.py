
"En esta primera etapa vamos a cargar los datos con la función Pandas"
"La idea es cargar los datos desde EJECUCIÓN PRESUPUESTARIA INGRESOS - 2026"
"Cargar datos de Codigo, Partida, Subpartida, Presupuesto y Meses de Enero hasta Agosto 2026 "

from pathlib import Path
import pandas as pd

RUTA = Path(__file__).parent / "EJECUCIÓN PRESUPUESTARIA INGRESOS - 2026.csv"


def cargar_datos(ruta):
    try:
        df = pd.read_csv(ruta, header=None)
        df = df.fillna("")
        df = df[df[1] != ""]
        
        
        return df
    except FileNotFoundError:
        print(f"Error: No se encontró el archivo {ruta}")
        return None


def limpiar_numeros(dato):
    if dato is None:
        return 0

    texto = str(dato).strip().replace(".", "").replace(" ", "")
    try:
        return float(texto.replace(",", "."))
    except ValueError:
        return 0


def sumar_fila(fila):
    return fila.map(limpiar_numeros).sum()

def agregar_total(datos):
    datos = datos.copy()
    columnas_meses = datos.columns[5:12]
    datos["Total"] = datos[columnas_meses].apply(sumar_fila, axis=1)
    return datos


def preparar_datos():
    datos = cargar_datos(RUTA)
    if datos is None:
        return None
    return agregar_total(datos)


if __name__ == "__main__":
    datos = preparar_datos()
    if datos is not None:
        vista_tabla = datos.copy()
        vista_tabla["Total"] = [f"{monto:.2f}" for monto in vista_tabla["Total"]]
        print(vista_tabla)
