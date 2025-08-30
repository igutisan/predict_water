import pandas as pd

# Cargar datos
archivo = "lluvia.xlsx"
df = pd.read_excel(archivo)

# Revisar primeras filas
print(df.head())