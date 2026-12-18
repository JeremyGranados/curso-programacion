
"En este parte corresponde a la parte de la app, para la interacccion con el usuario"
"en el cual consiste interacciones funcional, como filtro, consultas, indicadores y la generación del gráfico"
"Las consultas son las siguientes"
"1) Resumen"
"2) Mes comparacion , insertar mes_base y mes_a_comparar"
"3) Porcentaje mensual enero - agosto 2026"
"4) Promedio mensual enero- agosto 2026"
"5) Gráfico de barras"


    """
    Menú interactivo con el usuario , donde se realiza la carga de los datos
    y presenta las opciones al usuario para la consulta de datos, los calculos
    estadisticos y la exportación del gráfico desde los modulos de 
    datos.py, analisis.py y graficar.py y para ello se incluye la 
    importación matplotlib.pyplot para el gráfico del proyecto. 
    """
import matplotlib.pyplot as plt

from datos import preparar_datos

from pathlib import Path

from analisis import filtrar_derivados_petroleo, resumen_petroleo, promedio_mensual, porcentaje_mensual, comparar_meses

from graficar import graficar_barras_petroleo


df = preparar_datos()

if df is None:
    input("Cerrar sistema no se cargo datos. Presiona Enter para salir")
else:
    print("Bienvenido al análisis de las Ventas derivdas del Petroleo RECOPE Ene - Agos 2026. ")
    
    while True:
        print("1. Resumen")
        print("2. Comparacion de meses")
        print("3. Porcentaje mensual enero - agosto 2026")
        print("4. Promedio mensual enero - agosto 2026")
        print("5. Gráfico de barras")
        print("0. Salir")

        opcion = input("Seleccione una opcion: ").strip()

        if opcion == "1":
            
            petroleo = filtrar_derivados_petroleo(df)
            print(resumen_petroleo(petroleo))
        elif opcion == "2":
            petroleo = filtrar_derivados_petroleo(df)
            mes_base = input("Ingrese el mes base: ").strip()
            mes_a_comparar = input("Ingrese el mes a comparar: ").strip()
            print(comparar_meses(petroleo, mes_base, mes_a_comparar))
        elif opcion == "3":
            petroleo = filtrar_derivados_petroleo(df)
            print(porcentaje_mensual(petroleo))
        elif opcion == "4":
            petroleo = filtrar_derivados_petroleo(df)
            print(promedio_mensual(petroleo))
        elif opcion == "5":
            petroleo = filtrar_derivados_petroleo(df)
            ruta_imagen = Path(__file__).resolve().parent / "barras_petroleo.png"
            graficar_barras_petroleo(petroleo, ruta_imagen)
            print("Perfecto: gráfico guardado en:", ruta_imagen)
        elif opcion == "0":
            print("Hasta luego, exitos")
            break
        else:
            print("Opcion invalida, intentelo de nuevo.")
    