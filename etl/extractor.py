import os
import pandas as pd
from etl.errors import InvalidTransactionError

def read_csv(path: str) -> pd.DataFrame:
    if not os.path.exists(path):
        raise FileNotFoundError(f"El archivo no existe en la ruta: {path}")
    
    try:
        df = pd.read_csv(path)
        if df.empty:
            raise InvalidTransactionError("El archivo CSV está vacío.")
        return df
    except pd.errors.EmptyDataError:
        raise InvalidTransactionError("No se pudo leer el archivo: datos vacíos.")
    except pd.errors.ParserError:
        raise InvalidTransactionError("Error al parsear el archivo CSV.")
    except Exception as e:
        raise InvalidTransactionError(f"Error inesperado al leer el archivo: {str(e)}")
