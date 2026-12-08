"""FILTRO 4 · RETO — Combine condiciones
Cargue el CSV en datos y cree:

  dos_mil     años del 2000 al 2009
  criticos    menos de 60000 nacimientos Y más de 25000 defunciones
  orillas     años anteriores a 1955 O posteriores a 2020
  intermedios desde el año 2000, con nacimientos entre 70000 y 75000

RESULTADO ESPERADO: criticos tiene 5 filas y orillas tiene 9.

CÓMO ENCONTRAR EL CSV (está en la misma carpeta que este archivo)
    from pathlib import Path
    RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"

Compruebe: python verificar.py r4
"""

# Escriba TODO su código debajo de esta línea

from pathlib import Path

import pandas as pd

DATOS = Path(__file__).parent / "nacimientos_defunciones.csv"
datos = pd.read_csv(DATOS)

filtro = (datos['Año'] >= 1990) & (datos['Año'] <= 1999)
print(filtro)
noventas = datos[filtro]
print("\nDecada de los noventas: \n", noventas)

filtro = (datos["Nacimientos"] < 60000) & (datos["Defunciones"] > 25000)
criticos = datos[filtro]
print("\nVestores Criticos: \n", criticos)

intermedios = (datos["Año"] >= 2000 ) & (datos['Nacimientos']. between(70000, 75000))
intermedios = datos[filtro]
print (intermedios)


