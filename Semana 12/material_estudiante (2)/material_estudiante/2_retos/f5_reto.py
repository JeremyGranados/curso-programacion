"""FILTRO 5 · RETO — Preguntas sobre la población
Cargue el CSV en datos y cree:

  columna "Razon"   nacimientos divididos entre defunciones
  pocos             filas con Razon menor que 2, solo columnas "Año" y "Razon"
  top5              los 5 años con MÁS nacimientos, solo "Año" y "Nacimientos",
                    del mayor al menor
  anio_menor_saldo  el año donde (nacimientos - defunciones) fue más pequeño

Pista para el último: investigue idxmin.
RESULTADO ESPERADO: pocos tiene 4 filas.

CÓMO ENCONTRAR EL CSV (está en la misma carpeta que este archivo)
    from pathlib import Path
    RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"

Compruebe: python verificar.py r5
"""

# Escriba TODO su código debajo de esta línea

from pathlib import Path

import pandas as pd

DATOS = Path(__file__).parent / "nacimientos_defunciones.csv"
datos = pd.read_csv(DATOS)

datos["Razon"] = datos["Nacimientos"] / datos["Defunciones"]
print("\nColumnas de la razon son:")
print(datos.head(20))

pocos = datos.loc[datos["Razon"] < 2, ["Año", "Razon"]]
print("\nFilas con razon menor a 2")
print(pocos.head(10))

top5 = (
    datos.nlargest(5, "Nacimientos")[["Año", "Nacimientos"]]
)
print("\nLos Top son 5:")
print(top5)


anio_menor_saldo = datos.loc[
    (datos["Nacimientos"] - datos["Defunciones"]).idxmin(), "Año"
]
print("\nEl año donde fue más pequeño")
print(anio_menor_saldo)


