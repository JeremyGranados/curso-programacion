"""FILTRO 3 · GUIADO — Filtrar con UNA condición

PASOS
  1. Importe pandas y cargue el CSV en datos.
  2. Muestre la condición datos["Año"] >= 2010 sola. Observe: salen True y False.
  3. Use esa condición dentro de datos[...] y guárdela en desde_2010.
  4. Guarde en muchos_nacimientos los años con más de 80000 nacimientos.
  5. Muestre ambas tablas y cuántas filas tiene cada una.

CÓMO ENCONTRAR EL CSV (está en la misma carpeta que este archivo)
    from pathlib import Path
    RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"

Compruebe: python verificar.py g3
"""

# Escriba TODO su código debajo de esta línea
from pathlib import Path

import pandas as pd

DATOS = Path(__file__).parent / "nacimientos_defunciones.csv"
datos = pd.read_csv(DATOS)

print(datos['Año'] >= 2010)
filtro = datos['Año'] >= 2010
desde_2010 = datos[filtro]
print(desde_2010, "\nCantidad Registros:", len(desde_2010))

filtro = datos ["Nacimientos"] > 80000
muchos_nacimientos = datos[filtro]
print(muchos_nacimientos, '\nCantidad años:', len(muchos_nacimientos))




