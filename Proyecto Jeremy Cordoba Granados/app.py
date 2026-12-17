
"En este parte corresponde a la parte de la app, para la interacccion con el usuario"
"en el cual consiste interacciones funcional, como filtro, consultas, indicadores y la generación del gráfico"
"Las consultas son las siguientes"
"1) Resumen"
"2) Mes comparacion , insertar mes_base y mes_a_comparar"
"3) Porcentaje mensual enero - agosto 2026"
"4) Promedio mensual enero- agosto 2026"
"5) Gráfico de barras"

import matplotlib.pyplot as plt

from datos import preparar_datos

from analisis import filtrar_derivados_petroleo, resumen_petroleo, promedio_mensual, porcentaje_mensual, comparar_meses

from graficar import graficar_barras_petroleo

df = preparar_datos()
if df is None:
    input("Cerrar sistema no se cargo datos. Presiona Enter para salir")
else:
    pass