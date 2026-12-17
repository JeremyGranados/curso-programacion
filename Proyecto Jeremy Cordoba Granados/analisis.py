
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
    resultado = datos_petroleo.iloc[:, [columna_base, columna_comparar]].copy()
    resultado.columns = [mes_base.lower(), mes_a_comparar.lower()]
    return resultado

def calcular_ingresos_totales(datos_petroleo):
    if datos_petroleo is None or datos_petroleo.empty:
        return 0
    total = 0
    for col in columnas_meses.values():
        total += float(str(datos_petroleo.iloc[0, col]).replace (".", "").replace(",", "."))
    return total


def porcentaje_mensual(datos_petroleo):
    if datos_petroleo is None or datos_petroleo.empty:
        return 0
    total = calcular_ingresos_totales(datos_petroleo)
    if total == 0:
        return 0
    presupuesto = float(str(datos_petroleo.iloc[0, 2]).replace(".", "").replace(",", "."))
    if presupuesto == 0:
        return 0
    esperado = (presupuesto / 12) * 8
    porcentaje = ((total - esperado) / esperado) * 100
    return f"{porcentaje:.2f}%"



def promedio_mensual(datos_petroleo):
    if datos_petroleo is None or datos_petroleo.empty:
        return 0
    total = calcular_ingresos_totales(datos_petroleo)
    cantidad_meses = 8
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
    print(porcentaje_mensual(petroleo))
    print(promedio_mensual(petroleo))
    print(resumen_petroleo(petroleo))
