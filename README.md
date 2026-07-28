# ETL Project

This project implements an ETL (Extract, Transform, Load) pipeline that processes financial transactions from a CSV file, cleans and transforms the data, and generates a summary in new CSV files.

## Structure

- `etl/`: ETL process modules (extractor, transformer, loader, errors)
- `data/`: Folder for input and output CSV files
- `main.py`: Main script to run the ETL pipeline
- `requirements.txt`: Project dependencies

## Usage

1. Place your `transacciones.csv` file in the `data/` folder.
2. Install the dependencies:
   ```
   pip install -r requirements.txt
   ```
3. Run the pipeline:
   ```
   python main.py
   ```

The output files will be `data/transformadas.csv` and `data/resumen.csv`.
