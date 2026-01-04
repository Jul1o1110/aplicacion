import pandas as pd
import limpieza # ¡Importamos nuestro módulo simplificado!

def ejecutar_analisis():
    # --- PARTE 1: PREPARACIÓN Y LIMPIEZA ---
    ruta_archivo = "datos.csv" # Usamos el nombre de tu archivo
    
    # 1. Cargar datos
    df = limpieza.cargar_datos(ruta_archivo)
    if df is None:
        return

    # 2. Limpieza de Texto
    df = limpieza.limpiar_texto_simple(df, 'NombreProducto')

    # 3. Limpieza de Moneda
    # Asegúrate de que 'ValorVenta' es el nombre correcto en tu CSV
    df = limpieza.limpiar_moneda_simple(df, 'ValorVenta')
    
    print("\n--- PARTE 2: ANÁLISIS DE DATOS BÁSICO ---")

    # A. FILTRADO (Operación esencial: Seleccionar filas)
    # Pregunta: ¿Cuáles fueron las ventas superiores a $100?
    # Usamos la sintaxis simple de corchetes []
    ventas_altas = df[df['ValorVenta'] > 100]
    print(f"1. Total de ventas superiores a $100: {len(ventas_altas)}.")
    print("Primeras 3 ventas altas:")
    print(ventas_altas.head(3))

    # B. AGRUPACIÓN (Operación esencial: Groupby y Suma)
    # Pregunta: ¿Cuál fue el valor total vendido por cada producto?
    # Agrupamos por producto y sumamos los valores de venta.
    total_por_producto = df.groupby('NombreProducto')['ValorVenta'].sum()
    print("\n2. Valor total de ventas por cada producto (Agrupación):")
    print(total_por_producto)


if __name__ == "__main__":
    ejecutar_analisis()