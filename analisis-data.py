import pandas as pd

leer_archivo = r"C:\Users\USER\OneDrive\Desktop\Prueba simonmovilidad\data\yellow_tripdata_2025-07.parquet"

dataframe = pd.read_parquet(leer_archivo)

print("columnas disponibles en el D.F:")
print(dataframe.columns)
print("\nPrimeras 5 filas del archivo:")
print(dataframe.head())
print("\nResumen de información del archivo:")
print(dataframe.info())