import pandas as pd
import numpy as np
from scipy.interpolate import interp1d
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

# Cargar datos
def cargar_datos(archivo: str) -> pd.DataFrame:
    df = pd.read_excel(archivo)
    df["fecha"] = pd.to_datetime(df[["AÑO", "MES"]].assign(DIA=1).rename(columns={"AÑO": "year", "MES": "month", "DIA": "day"}))
    df = df.set_index("fecha")
    return df

# Interpolación de datos
def interpolar_datos(df: pd.DataFrame) -> pd.DataFrame:

    df = df.rename(columns={"AÑO": "year", "MES": "month", "ACUMULADO": "acumulado"})
    
    df["fecha"] = pd.to_datetime(df[["year", "month"]].assign(day=1))
    
    df["dias_desde_inicio"] = (df["fecha"] - df["fecha"].min()).dt.days
    
    # Crear función de interpolación cúbica
    interp_func = interp1d(df["dias_desde_inicio"], df["acumulado"], kind="cubic", fill_value="extrapolate")
    
    dias_diarios = np.arange(df["dias_desde_inicio"].min(), df["dias_desde_inicio"].max() + 1)
    
    # Aplicar la función de interpolación para obtener valores diarios
    lluvia_diaria = interp_func(dias_diarios)
    
    fechas_diarias = df["fecha"].min() + pd.to_timedelta(dias_diarios, unit="D")
    
    return pd.DataFrame({"fecha": fechas_diarias, "lluvia_mm": lluvia_diaria})

# Modelo de predicción
def entrenar_modelo(df: pd.DataFrame):
    df["mes"] = df.index.month
    df["año"] = df.index.year
    X = df[["mes", "año"]]
    y = df["ACUMULADO"]
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    modelo = LinearRegression()
    modelo.fit(X_train, y_train)
    
    return modelo

# Predicción de lluvia
def predecir_lluvia(modelo, mes: int, año: int):
    prediccion = modelo.predict([[mes, año]])[0]
    return max(0, prediccion)  # Evitar valores negativos

# Graficar los datos
def graficar_lluvia(df: pd.DataFrame):
    plt.figure(figsize=(12,6))
    sns.lineplot(data=df, x=df.index, y="ACUMULADO", marker="o")
    plt.title("Lluvia acumulada mensual")
    plt.xlabel("Fecha")
    plt.ylabel("Lluvia (mm)")
    plt.grid()
    plt.show()


archivo = "lluvia.xlsx"
df = cargar_datos(archivo)
df_diario = interpolar_datos(df)
modelo = entrenar_modelo(df)

total_agua = np.trapezoid(df_diario["lluvia_mm"], dx=1)
print(f"Cantidad total de agua caída estimada: {total_agua:.2f} mm")

# Predicción de lluvia para un mes específico
año_pred = 2025
mes_pred = 5
lluvia_predicha = predecir_lluvia(modelo, mes_pred, año_pred)
print(f"Predicción de lluvia para {mes_pred}/{año_pred}: {lluvia_predicha:.2f} mm")

graficar_lluvia(df)

