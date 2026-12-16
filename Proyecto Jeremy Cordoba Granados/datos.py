
"En esta primera etapa vamos a cargar los datos con la función Pandas"
"La idea es cargar los datos desde EJECUCIÓN PRESUPUESTARIA INGRESOS - 2026"
"Cargar datos de Codigo, Partida, Subpartida, Presupuesto y Meses de Enero hasta Agosto 2026 "

from pathlib import Path
import pandas as pd

RUTA = Path(__file__).parent / "EJECUCIÓN PRESUPUESTARIA INGRESOS - 2026.csv"


def cargar_datos():
    """Carga los datos presupuestarios desde el archivo CSV."""
    return pd.read_csv(RUTA, sep=None, engine="python", encoding="utf-8-sig")