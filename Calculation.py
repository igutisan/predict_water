from scipy.integrate import trapz

# Calcular la integral de acumulación de agua

def calculation(archivo_csv):

    agua_acumulada = trapz(df_diario['lluvia_mm'], df_diario['dia'])
    print(f"Cantidad total de agua acumulada en el año: {agua_acumulada} mm")
