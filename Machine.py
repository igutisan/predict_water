import pandas as pd
import numpy as np
from scipy.interpolate import interp1d

def procesar_datos(archivo_csv):
    df = pd.read_csv(archivo_csv)
    dias = np.linspace(1, 365, num=len(df))  
    dias_nuevos = np.linspace(1, 365, num=365)  

    interpolador = interp1d(dias, df['lluvia_mm'], kind='cubic')
    lluvia_diaria = interpolador(dias_nuevos)
    
    return pd.DataFrame({'dia': dias_nuevos, 'lluvia_mm': lluvia_diaria})