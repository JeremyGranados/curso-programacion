"""E05 — Diccionarios

SE PIDE
    1) Ejecute el programa y anote el mensaje (o lo que sale mal).
    R/ sale KeyError: 'Grupo' apuntando a print("Grupo:", estudiante["Grupo"])
    2) Clasifique el error, explique la causa con sus palabras y corríjalo.
    R/ El error estaba que estaba grupo como mayuscula, cuando realmente en el diccionario
    grupo esta minisucula y es igual a B dentro de las listas. 
    3) Compruebe que la salida coincide con la ESPERADA y anótelo en la bitácora.
    Ejecute desde la carpeta material_investigacion:  python A_errores/e05_clave.py

SALIDA ESPERADA
    Nombre: Luis
    Grupo: B
"""
estudiante = {"nombre": "Luis", "edad": 18, "grupo": "B"}
print("Nombre:", estudiante["nombre"])
print("Grupo:", estudiante["grupo"])
