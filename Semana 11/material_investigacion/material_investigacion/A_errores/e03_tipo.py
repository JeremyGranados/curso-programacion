"""E03 — Texto y números

SE PIDE
    1) Ejecute el programa y anote el mensaje (o lo que sale mal).
    R/ El error que muestra es TypeError: can only concatenate str (not "int") to str, señalando
    print("Hola"+ nombre + ", tienes " + edad + "años")
    2) Clasifique el error, explique la causa con sus palabras y corríjalo.
    El error era la variable nombre y edad no esta formateadas de cadenas de texto con f" y no estaban
    marcadas con llaves {} para marcar su posición. 
    3) Compruebe que la salida coincide con la ESPERADA y anótelo en la bitácora.
    Si ahora su salida es Hola Ana, tiene 17 años. 
    Ejecute desde la carpeta material_investigacion:  python A_errores/e03_tipo.py

SALIDA ESPERADA
    Hola Ana, tienes 17 años
"""
nombre = "Ana"
edad = 17
print(f"Hola {nombre}, tienes {edad} años")
