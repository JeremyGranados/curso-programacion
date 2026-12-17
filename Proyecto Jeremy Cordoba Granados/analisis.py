
"Aca se va obtener los siguientes datos, filtro de ventas derivadas de petroleo de enero a agosto 2026"
"comparacion de los meses: enero, febrero, marzo, abril, mayo, junio, julio y agosto 2026"
"Calculo ingresos totales"
"Porcentaje mensual"
"Promedio mensual"

partida_petroleo = "Venta de productos derivados de petróleo "


def filtrar_derivados_petroleo(datos):
    if datos is None or datos.empty:
        return datos
    filtrado = datos[datos.iloc[:, 1].astype(str).str.strip() == partida_petroleo.strip()]
    if not filtrado.empty:
        return filtrado
    return None


mes_base = "enero"

mes_a_comparar = "agosto"

columnas_meses = {
    "enero": 5,
    "febrero": 6,
    "marzo": 7,
    "abril": 8,
    "mayo": 9,
    "junio": 10,
    "julio": 11,
    "agosto": 12,
}

def comparar_meses(datos_petroleo, mes_base, mes_a_comparar):
    if datos_petroleo is None or datos_petroleo.empty:
        return None

    columna_base = columnas_meses.get(mes_base.lower())
    columna_comparar = columnas_meses.get(mes_a_comparar.lower())
    if columna_base is None or columna_comparar is None:
        return None

    return datos_petroleo.iloc[:, [columna_base, columna_comparar]]


columna_enero_agosto = range(5,12)

def calcular_ingresos_totales(datos_petroleo):
    if datos_petroleo is None or datos_petroleo.empty:
        return 0
    total = 0
    for col in columna_enero_agosto:
        total += float(str(datos_petroleo.iloc[0, col]).replace (".", "").replace(",", "."))
    return total


def porcentaje_mensual(datos_petroleo, mes):
    if datos_petroleo is None or datos_petroleo.empty:
        return 0
    total = calcular_ingresos_totales(datos_petroleo)
    if total == 0:
        return 0
    col = columnas_meses.get(mes.lower())
    if col is None:
        return 0
    monto_mes = float(str(datos_petroleo.iloc[0, col]).replace(".", "").replace(",", "."))
    porcentaje = (monto_mes / total) * 100
    return f"{porcentaje:.2f}%"



def promedio_mensual(datos_petroleo):
    if datos_petroleo is None or datos_petroleo.empty:
        return 0
    total = calcular_ingresos_totales(datos_petroleo)
    cantidad_meses = len(columna_enero_agosto)
    if cantidad_meses == 0: return 0
    return total / cantidad_meses


def resumen_petroleo(datos_petroleo):
    if datos_petroleo is None or datos_petroleo.empty:
        return "datos de petróleo no disponibles"
    total = calcular_ingresos_totales(datos_petroleo)
    promedio = promedio_mensual(datos_petroleo)

    return f"Resumen (Ene - Ago 2026) | Total: {total:,.2f} | Promedio mensual: {promedio:,.2f}"


if __name__ == "__main__":
    from datos import preparar_datos
    tabla = preparar_datos()
    petroleo = filtrar_derivados_petroleo(tabla)
    print(petroleo)
    print(comparar_meses(petroleo, "enero", "agosto"))
    print(calcular_ingresos_totales(petroleo))
    print(porcentaje_mensual(petroleo,"enero"))
    print(promedio_mensual(petroleo))
    print(resumen_petroleo(petroleo))
