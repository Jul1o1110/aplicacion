import pandas as pd

# 1. Cargar Datos
def cargar_datos(nombre_archivo):
    """Carga un archivo CSV en un DataFrame de Pandas."""
    try:
        df = pd.read_csv(nombre_archivo)
        print("✅ Archivo cargado.")
        return df
    except FileNotFoundError:
        print("❌ Archivo no encontrado. Revisa el nombre.")
        return None

# 2. Limpieza de Texto Simple (Quitar mayúsculas)
def limpiar_texto_simple(df, columna):
    """Convierte texto a minúsculas para estandarizar."""
    if columna in df.columns:
        # Usamos .apply() para aplicar una función simple a cada elemento.
        # Esto es más fácil de entender que .str.lower().
        df[columna] = df[columna].apply(lambda x: str(x).lower())
        print(f"✨ Columna '{columna}' estandarizada a minúsculas.")
    return df

# 3. Limpieza de Moneda Simple (Quitar el '$' manualmente)
def limpiar_moneda_simple(df, columna_moneda):
    """Quita el signo '$', maneja nulos y convierte la columna a número entero."""
    if columna_moneda in df.columns:
        
        # 1. Reemplazar $ y cualquier espacio/carácter no deseado por vacío
        df[columna_moneda] = df[columna_moneda].astype(str).str.replace('$', '', regex=False)
        df[columna_moneda] = df[columna_moneda].str.strip() # Quita espacios extra
        
        # 2. Convertir a float (decimal) primero. Los nulos se vuelven NaN.
        # Esto nos ayuda a manejar el 'nan' de forma estándar.
        df[columna_moneda] = pd.to_numeric(df[columna_moneda], errors='coerce') 
        
        # 3. Rellenar cualquier NaN que quede con 0 y convertir a entero (int)
        df[columna_moneda] = df[columna_moneda].fillna(0).astype(int)
        
        print(f"💰 Columna '{columna_moneda}' limpiada y convertida a número entero.")
    return df