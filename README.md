# Procesado de Datos TLC - Prueba Técnica junior, Python y la libreria de pandas y pyarrow

## Descripción
Este proyecto procesa registros de viajes de taxis en NYC en formato Parquet y genera dos archivos CSV:

1. **ultima_ubicacion.csv**: La ultima ubicación de cada vehículo
2. **viajes_por_hora.csv** - El total de viajes iniciados por hora del día

## Herramientas Utilizadas
- **Lenguaje**: Python 3.13
- **Librerías principales**:
  - `pandas` - Procesamiento de datos y manipulacion  
  - `pyarrow` - Lectura y procesamiento de datos en memoria
  - `pip install pandas pyarrow`


## Instalación
### 1. Requisitos previos
Tener Python 3.13 instalado. Verifica con:
```bash
python --version
```

### 2. Instalar dependencias
Crea un archivo `requirements.txt` (o usa el comando) e instala las dependencias:
```bash
pip install -r requirements.txt
```

**Contenido del requirements.txt:**
```
pandas>=1.5.0
pyarrow>=10.0.0
```
## Uso

### Paso 1: Descargar datos
Descarga un archivo Parquet desde la página oficial de años recientes o anteriores:
https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page
Por ejemplo: `yellow_tripdata_2025-07.parquet`

### Paso 2: Ejecutar el script
```bash
python csv-archivos.py
```

### Paso 3: Resultados
El script generará dos archivos en el mismo directorio:
- `ultima_ubicacion.csv`
- `viajes_por_hora.csv`

## Descripción de Archivos csv

### ultima_ubicacion.csv
Contiene la última ubicación conocida de cada vehículo durante el día del mes del archivo .parquet.

**Columnas:**
- `vehicle_id` - Identificador del vehículo (PULocationID)
- `ultimo_timestamp` - Fecha y hora del último viaje de cada vehículo
- `ultima_latitud` - ID de zona de pickup del último viaje (Nota: archivos TLC 2009+ no incluyen coordenadas reales por temas de seguridad)
- `ultima_longitud` - Distancia del último viaje en millas (Nota: esta es una aproximación del desplazamiento realizada)

**Nota importante:**  A partir de 2016-+, los archivos oficiales del TLC eliminaron las columnas `pickup_latitude` y `pickup_longitude`. para optimizar el almacenamiento. Por esta limitación, adaptamos el script para usar `PULocationID` y `trip_distance`como aproximación de la ubicación geográfica. Si necesitas explorar las columnas disponibles en tu archivo Parquet, puedes usar un pequeño script de análisis para inspeccionar la estructura de datos antes de procesarlos. 

```bash
python analisis-data.py
```

**Ejemplo:**
```
 VendorID tpep_pickup_datetime tpep_dropoff_datetime  ...  congestion_surcharge  Airport_fee  cbd_congestion_fee
0         1  2025-07-01 00:29:37   2025-07-01 00:45:30  ...                   0.0         1.75                0.00
1         1  2025-07-01 00:23:28   2025-07-01 01:07:44  ...                   2.5         1.75                0.00
2         2  2025-07-01 00:53:50   2025-07-01 01:27:12  ...                   2.5         1.75                0.75
3         2  2025-07-01 00:58:49   2025-07-01 01:15:55  ...                   2.5         1.75                0.75
4         2  2025-07-01 00:09:22   2025-07-01 00:23:54  ...                   2.5         0.00                0.75

```

### viajes_por_hora.csv
Resumen de viajes iniciados por cada hora del día.

**Columnas:**
- `hora_del_dia` - Horas del día 
- `total_viajes` - El Total de viajes que iniciaron en esa hora

**Ejemplo:**
```
hora_del_dia,total_viajes
0,1542
1,823
2,445
3,312
4,156
...
23,1256
```

## Ejemplo Completo de Ejecución

```bash
# Asegúrate de tener el archivo Parquet en el mismo directorio
# Por ejemplo: data/yellow_tripdata_2025-07.parquet
# Ejecutar el script
python process_data.py

# Salida esperada por la consola cuando se ejecuta el script:
# Consultando archivo: data/yellow_tripdata_2025-07.parquet
# Archivo cargado exitosamente. Registros: 3898963
# Vehículos únicos: 261
# Primeras 5 filas:
# vehicle_id    ultimo_timestamp  ultima_locacion_destino  distancia_ultimo_viaje
#         1 2025-07-31 21:50:43                        1                    0.00
#         2 2025-07-31 07:16:49                      170                   17.11
#         3 2025-07-31 21:11:25                      242                    2.61
#         4 2025-07-31 23:58:56                       48                    3.84
#         5 2025-07-11 14:35:20                       84                    1.61
#El primer reporte se a guardado en: ultima_ubicacion.csv
#
#Generando Reporte 2: Viajes por Hora...
#Generando el Archivo viajes_por_hora.csv...
#El segundo reporte se a guardado en: viajes_por_hora.csv
#Horas analizadas: 0-23
#Total de viajes en el día: 3898963
#Primeras 5 horas:
#hora_del_dia  total_viajes
#           0        122885
#           1         81606
#           2         53755
#           3         37293
#           4         29808
#¡Se a generado correctamente!
```

## Estructura del Proyecto

```
.
├── data/yellow_tripdata_2025-07.parquet  #Archivo TCL Descargado
├── env                                   #Entorno virtual
├── .gitignore                            #Archivos que no se suben 
├── analisis-data.py                      #Script Para leer los datos 
├── csv-archivos.py                       #Script principal
├── README.md                             #Documento explicable
├── requirements.txt                      #lista de dependencias
├── ultima_ubicacion.csv                  # Salida 1 (generada por el script)
└── viajes_por_hora.csv                   # Salida 2 (generada generada por el script)
```

## Notas Técnicas

- El script valida la existencia de las columnas requeridas antes de procesar
- Maneja automáticamente conversiones de tipos (timestamps)
- Asegura que todas las horas (0-23) aparezcan en el reporte de viajes_por_hora, aunque sea con 0 viajes
- Ordena los resultados para mejor visualizacion
- Incluye mensajes de progreso y estadísticas
- Calcula correctamente el último viaje por vehículo basado en el timestamp

## Resolución de Problemas

### Error: "No se encontró el archivo"
```
Error: No se encontró el archivo yellow_tripdata_2025-07.parquet
```
**Solución**: Verifica que el archivo Parquet esté en el mismo directorio que `process_data.py` o proporciona la ruta completa en el código.

### Error: "Faltan columnas requeridas"
```
Error: Faltan columnas requeridas: ['tpep_pickup_datetime']
```
**Solución**: Asegúrate de estar usando un archivo del TLC oficial con el esquema correcto.

### Error: "ModuleNotFoundError: No module named 'pandas'"
**Solución**: Ejecuta `pip install -r requirements.txt` para instalar las dependencias.

## Consideraciones sobre los Datos del TLC

Los archivos del TLC han evolucionado con el tiempo:

- **2009-2025**: Incluyen `PULocationID` y `DOLocationID` (IDs de zona), pero NO incluyen coordenadas de longitud y latitud por normas de seguridad

Este script se adapta automáticamente a la disponibilidad de datos usando `PULocationID` y `trip_distance` como aproximación cuando no hay coordenadas disponibles.

## Autor
Jhonatan Julian moreno prueba Técnica - Ingeniero de Datos Junior

## Licencia
Los datos provienen del NYC Taxi and Limousine Commission gracias