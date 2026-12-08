"""E04 — Listas y ciclos

SE PIDE
    1) Ejecute el programa y anote el mensaje (o lo que sale mal).
    R/ IndexError: list index out of range señalando a total += notas [i]
    2) Clasifique el error, explique la causa con sus palabras y corríjalo.
    R/ El error estaba que en range(len(notas) + 1), ese error de indice a que solamente hay 0, 1, 2, no hay
    ningun tercer indice en esta ocasion y al intentar usar +1 causaba ese error de un indice que no estaba,
    por eso se utiliza solamente range(len(notas)): total += notas [i], para contar los que estan que son
    0,1,2.
    3) Compruebe que la salida coincide con la ESPERADA y anótelo en la bitácora.
    Ejecute desde la carpeta material_investigacion:  python A_errores/e04_indice.py

SALIDA ESPERADA
    Promedio: 80.0
"""
notas = [80, 90, 70]
total = 0
for i in range(len(notas)):
    total += notas[i]
print("Promedio:", total / len(notas))
