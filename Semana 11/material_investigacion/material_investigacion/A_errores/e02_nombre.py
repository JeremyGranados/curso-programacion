"""E02 — Nombres de variables

SE PIDE
    1) Ejecute el programa y anote el mensaje (o lo que sale mal).
    R/ el mensaje aparece es NameError: name 'totl' is not defined. Did you mean: 'total'? señalando 
    el error print("total:", totl). 
    2) Clasifique el error, explique la causa con sus palabras y corríjalo.
    3) Compruebe que la salida coincide con la ESPERADA y anótelo en la bitácora.
    R/ Si el resultado dio 4500
    Ejecute desde la carpeta material_investigacion:  python A_errores/e02_nombre.py

SALIDA ESPERADA
    Total: 4500
"""
precio = 1500
cantidad = 3
total = precio * cantidad
print("Total:", total)
