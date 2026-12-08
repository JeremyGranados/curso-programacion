"""FILTRO 5 · GUIADO — Columna nueva, elegir columnas y ordenar

PASOS
  1. Importe pandas y cargue el CSV en datos.
  2. Cree la columna "Saldo": nacimientos menos defunciones.
  3. saldo_bajo: con loc, filas con Saldo menor que 30000 y solo las columnas "Año" y "Saldo".
  4. ordenados: datos ordenados por "Saldo" de menor a mayor.
  5. Muestre saldo_bajo y las primeras 5 filas de ordenados.

CÓMO ENCONTRAR EL CSV (está en la misma carpeta que este archivo)
    from pathlib import Path
    RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"

Compruebe: python verificar.py g5
"""

# Escriba TODO su código debajo de esta línea

from pathlib import Path

import pandas as pd
import numpy as np

DATOS = Path(__file__).parent / "nacimientos_defunciones.csv"
datos = pd.read_csv(DATOS)

datos ['Saldo'] = datos['Nacimientos'] - datos['Defunciones']
condiciones = [
  datos['Saldo'] > 0,
  datos['Saldo'] < 0,
  datos['Saldo'] == 0
]

etiquetas = [
  "Crecimiento positivo",
  "Decrecimiento",
  "Crecimiento cero"
]

datos["Indicador"] = np.select(condiciones, etiquetas, default= "Sin Datos")
print (datos.head())
print (datos.tail())

#Año con mas crecimiento poblacional y año con menos crecimiento 
filtro = datos['Saldo'].idxmax()
anio_max = datos.loc[filtro]

print(f"Saldo más alto: {anio_max ['Año']} con {anio_max['Saldo']} nacimientos más que defunciones ")


#Año poblacional más bajo 
filtro_min = datos['Saldo'].idxmin()
anio_min = datos.loc[filtro_min]
print(f" Saldo más bajo fue : {anio_min ['Año']} con {anio_min['Saldo']} nacimientos más que defunciones ")

#Calculo de variación porcentual contra el año anterior (cambio interanual)
datos ["Cambio_Anual"] = datos["Saldo"].diff()

condiciones = [
  datos['Cambio_Anual'] > 0,
  datos['Cambio_Anual'] < 0,
  datos['Cambio_Anual'] == 0
]

etiquetas = [
  "Crecimiento positivo",
  "Decrecimiento",
  "Crecimiento cero"
]

datos["Indicador"] = np.select(condiciones, etiquetas, default= "Sin Datos")

print(datos.head(20))

ordenados = datos.sort_values(by= "Saldo", ascending=True)
print("\nLos 20 años con menor saldo poblacional son: ")
print(ordenados[["Año", "Saldo"]].head(10))


ordenados = datos.sort_values(by= "Saldo", ascending= False)
print("\nLos 20 años con mayor saldo poblacional son: ")
print(ordenados[["Año", "Saldo"]].head(10))