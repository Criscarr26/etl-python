# ETL Proyecto

Este proyecto implementa un pipeline ETL (Extract, Transform, Load) para procesar transacciones financieras desde un archivo CSV, limpiar y transformar los datos, y generar un resumen en nuevos archivos CSV.

## Estructura

- `etl/`: Módulos del proceso ETL (extractor, transformer, loader, errors)
- `data/`: Carpeta para archivos de entrada y salida CSV
- `main.py`: Script principal para ejecutar el pipeline ETL
- `requirements.txt`: Dependencias del proyecto

## Uso

1. Coloca tu archivo `transacciones.csv` en la carpeta `data/`.
2. Instala las dependencias:
   ```
   pip install -r requirements.txt
   ```
3. Ejecuta el pipeline:
   ```
   python main.py
   ```

Los archivos de salida serán `data/transformadas.csv` y `data/resumen.csv`.
