
"En esta primera etapa vamos a cargar los datos con la función Pandas"
"La idea es cargar los datos desde EJECUCIÓN PRESUPUESTARIA INGRESOS - 2026"
"Cargar datos de Codigo, Partida, Subpartida, Presupuesto y Meses de Enero hasta Agosto 2026 "

    
"""
  Aca se carga y realiza la preparacion del CSV de EJECUCIÓN 
  PRESUPUESTARIA INGRESOS - 2026 CSV sin encabezados (header=None)
  que se va a trabajar con números de columnas en vez de nombres para
  el resto del proyecto
"""
from pathlib import Path
import pandas as pd

RUTA = Path(__file__).parent / "EJECUCIÓN PRESUPUESTARIA INGRESOS - 2026.csv"


def cargar_datos(ruta):
    """
    En esta parte se va a leer el CSV sin fila de titulos y
    va a rellenar columnas vacías con ("") para evitar que aparezca columnas sin valor
    y deja las que contienen datos y realice el descarte de filas sin partida
    para evitar que el programa caiga por si falta el archivo
    """
    try:
        df = pd.read_csv(ruta, header=None)
        df = df.fillna("")
        df = df[df[1] != ""]
        
        return df
    except FileNotFoundError:
        print(f"Error: No se encontró el archivo {ruta}")
        return None


def limpiar_numeros(dato):
    """
    En esta parte va a convertir el texto numerico a reemplazarlo con
    puntos de miles y coma decimal para los números con float y que Python
    lo lea como valor y no como un str.
    """
    if dato is None:
        return 0

    texto = str(dato).strip().replace(".", "").replace(" ", "")
    try:
        return float(texto.replace(",", "."))
    except ValueError:
        return 0


def sumar_fila(fila):
    return fila.map(limpiar_numeros).sum()
    
"""
Aca se le va aplicar a limpiar_numeros para cada celda
de una fila y realizar la suma de sus valores. 
 """

def agregar_total(datos):
    """
    Se va a crear una copia de la tabla y se le agrega la
    columna Total junto con la suma mensual, tambien revisa
    el rango[5:12] 5= Enero y 12 = Agosto.
    """
    
    datos = datos.copy()
    columnas_meses = datos.columns[5:12]
    datos["Total"] = datos[columnas_meses].apply(sumar_fila, axis=1)
    return datos


def preparar_datos():
    """
    Realiza la carga del archivo y el calculo del total
    """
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
