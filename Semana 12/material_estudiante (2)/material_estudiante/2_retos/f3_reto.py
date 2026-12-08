"""FILTRO 3 · RETO — Su propio año
Cargue el CSV en datos y cree:

  MI_ANIO              su año de nacimiento (número entre 1950 y 2024)
  desde_mi_anio        registros desde MI_ANIO en adelante (incluido)
  muchas_defunciones   registros con más de 25000 defunciones
  registro_MI_ANIO       el registro del año MI_ANIO

Muestre cada tabla y su cantidad de filas.
RESULTADO ESPERADO: muchas_defunciones tiene 5 filas.

CÓMO ENCONTRAR EL CSV (está en la misma carpeta que este archivo)
    from pathlib import Path
    RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"

Compruebe: python verificar.py r3
"""

# Escriba TODO su código debajo de esta línea

import pandas as pd
from pathlib import Path

MI_ANIO = 2002  # Cambie este valor a su año de nacimiento
DATOS = Path(__file__).parent / "nacimientos_defunciones.csv"
datos = pd.read_csv(DATOS)

desde_mi_anio = datos[datos["Año"] >= MI_ANIO]
muchas_defunciones = datos[datos["Defunciones"] > 25000]
registro_MI_ANIO = datos[datos["Año"] == MI_ANIO]

filtro = ["Año", "Nacimientos", "Defunciones"]
print("Registros desde mi año de nacimiento (incluido):")
print(desde_mi_anio[filtro])
print(f"\nCantidad de registros desde {MI_ANIO}: {len(desde_mi_anio)}")
print("\nRegistros con más de 25000 defunciones:")
print(muchas_defunciones[filtro])
print(f"\nCantidad de registros con más de 25000 defunciones: {len(muchas_defunciones)}")
print(f"\nRegistro del año {MI_ANIO}:")
print(registro_MI_ANIO[filtro])