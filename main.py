from etl.extractor import read_csv
from etl.transformer import TransactionTransformer, generate_summary
from etl.loader import save_to_csv

if __name__ == "__main__":
    path_input = "data/transacciones.csv"
    path_output_data = "data/transformadas.csv"
    path_output_summary = "data/resumen.csv"

    try:
        df = read_csv(path_input)

        transformer = TransactionTransformer()
        df = transformer.clean_data(df)
        df = transformer.normalize_tipo(df)
        df = transformer.convert_currency(df)

        summary = generate_summary(df)

        save_to_csv(df, path_output_data)
        save_to_csv(summary, path_output_summary)

    except Exception as e:
        print(f"❌ Error en ejecución del ETL: {e}")
