import os
import pandas as pd
from etl.errors import InvalidTransactionError

def save_to_csv(df: pd.DataFrame, path: str):
    try:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        df.to_csv(path, index=False)
        print(f"✅ Archivo guardado correctamente en: {path}")
    except Exception as e:
        raise InvalidTransactionError(f"Error al guardar archivo CSV: {str(e)}")
