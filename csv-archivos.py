import pandas as pd
import sys
from pathlib import Path

def procesamiento_data_frame(parquet_file):
    """
    Procesa los datos de los viajes TLC y genera dos reportes CSV
    Args:
        parquet_file (str): Ruta al archivo Parquet de entrada
    """
    print(f"Consultando archivo: {parquet_file}")
    try:
        dataframe = pd.read_parquet(parquet_file)
    except FileNotFoundError:
        print(f"Error: No se encontró el archivo {parquet_file}")
        sys.exit(1)
    except Exception as e:
        print(f"Error al leer el archivo: {e}")
        sys.exit(1)
    
    columnas_requeridas = ['tpep_pickup_datetime', 'PULocationID']
    columnas_faltantes = [col for col in columnas_requeridas if col not in dataframe.columns]
    
    if columnas_faltantes:
        print(f"Error: Faltan columnas: {columnas_faltantes}")
        print(f"Columnas disponibles: {list(dataframe.columns)}")
        sys.exit(1)
    
    print(f"Archivo cargado exitosamente. Registros: {len(dataframe)}")

    # REPORTE 1
    print("\nGenerando el Archivo ultima_ubicacion.csv...")
    dataframe['tpep_pickup_datetime'] = pd.to_datetime(dataframe['tpep_pickup_datetime'])
    ultima_ubicacion = dataframe.loc[dataframe.groupby('PULocationID')['tpep_pickup_datetime'].idxmax()]    
    ultima_ubicacion_reporte = ultima_ubicacion[['PULocationID', 'tpep_pickup_datetime', 'DOLocationID', 'trip_distance']].copy()
    ultima_ubicacion_reporte.columns = ['vehicle_id', 'ultimo_timestamp', 'ultima_locacion_destino', 'distancia_ultimo_viaje']
    ultima_ubicacion_reporte = ultima_ubicacion_reporte.sort_values('vehicle_id').reset_index(drop=True)   
    archivo_salida_1 = 'ultima_ubicacion.csv'
    ultima_ubicacion_reporte.to_csv(archivo_salida_1, index=False)
    #impresion en consola de el primer archivo csv
    print(f"El primer reporte se a guardado en: {archivo_salida_1}")
    print(f"Vehículos únicos: {len(ultima_ubicacion_reporte)}")
    print(f"Primeras 5 filas:")
    print(ultima_ubicacion_reporte.head().to_string(index=False))

    # REPORTE 2
    print("\nGenerando el Archivo viajes_por_hora.csv...")
    dataframe['hora_del_dia'] = dataframe['tpep_pickup_datetime'].dt.hour
    viajes_por_hora = dataframe.groupby('hora_del_dia').size().reset_index(name='total_viajes')
    todas_horas = pd.DataFrame({'hora_del_dia': range(24)})
    viajes_por_hora = todas_horas.merge(viajes_por_hora, on='hora_del_dia', how='left')
    viajes_por_hora['total_viajes'] = viajes_por_hora['total_viajes'].fillna(0).astype(int)
    archivo_salida_2 = 'viajes_por_hora.csv'
    viajes_por_hora.to_csv(archivo_salida_2, index=False)
    #impresion en consola de el segundo archivo csv
    print(f"El segundo reporte se a guardado en: {archivo_salida_2}")
    print(f"Horas analizadas: 0-23")
    print(f"Total de viajes en el día: {viajes_por_hora['total_viajes'].sum()}")
    print(f"Primeras 5 horas:")
    print(viajes_por_hora.head().to_string(index=False))
    print("\n" + "="*50)
    print("¡Se a generado correctamente!")
    print("="*50)
    print(f"\nArchivos generados:")
    print(f"  1. {archivo_salida_1}")
    print(f"  2. {archivo_salida_2}")

if __name__ == "__main__":
    parquet_file = "data/yellow_tripdata_2025-07.parquet"
    procesamiento_data_frame(parquet_file)