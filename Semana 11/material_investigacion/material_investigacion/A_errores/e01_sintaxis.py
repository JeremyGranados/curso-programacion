"""E01 — Sintaxis

SE PIDE
    1) Ejecute el programa y anote el mensaje (o lo que sale mal).
    R/ El mensaje que dio fue SyntaxError: expected ':' marcando if nota >= 70 señalando al 70.
    2) Clasifique el error, explique la causa con sus palabras y corríjalo.
    R/ El error fue que falto fue colocar el ':' despues del 70 para obtener el resultado final.
    3) Compruebe que la salida coincide con la ESPERADA y anótelo en la bitácora.
    Su salida ahora es correcta da como resultado "aprobado"
    Ejecute desde la carpeta material_investigacion:  python A_errores/e01_sintaxis.py

SALIDA ESPERADA
    Aprobado
"""
nota = 85
if nota >= 70:
    print("Aprobado")
else:
    print("Reprobado")
