
"En este parte de graficos, se va a gener un grafico de barras"
"Es representar las Venta de productos derivado de petroleo de los meses de Enero a Agosto 2026"

import matplotlib.pyplot as plt
from analisis import columnas_meses, filtrar_derivados_petroleo

def graficar_barras_petroleo(datos_petroleo, archivo):
    if datos_petroleo is None or datos_petroleo.empty:
        return None 
    meses = list(columnas_meses.keys())
    montos = [float(str(datos_petroleo.iloc[0, col]).replace(".", "").replace(",", ".")) for col in columnas_meses.values()]
    fig, ejes = plt.subplots(figsize=(10,6))
    ejes.bar(meses, montos)
    ejes.set_title("Ventas de productos derivados de petróleo (Ene-Ago 2026)")
    ejes.set_xlabel("Mes")
    ejes.set_ylabel ("Monto")
    plt.tight_layout()
    plt.savefig(archivo)
    plt.close(fig)
    return ejes 

if __name__ == "__main__":
    from pathlib import Path
    from datos import preparar_datos
    
    tabla = preparar_datos()
    petroleo = filtrar_derivados_petroleo(tabla)
    carpeta = Path(__file__).parent
    graficar_barras_petroleo(petroleo, carpeta / "barras_petroleo.png")
    print("Gráfico guardado en:", carpeta / "barras_petroleo.png")
