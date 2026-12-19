import os
import pandas as pd
from etl.errors import InvalidTransactionError

def read_csv(path: str) -> pd.DataFrame:
    if not os.path.exists(path):
        raise FileNotFoundError(f"Input CSV does not exist: {path}")
    
    try:
        df = pd.read_csv(path)
        if df.empty:
            raise InvalidTransactionError("The input CSV contains no transactions.")
        required = {"id_transaccion", "fecha", "tipo", "monto", "moneda", "cliente_id"}
        missing = required.difference(df.columns)
        if missing:
            raise InvalidTransactionError(
                f"Input CSV is missing required columns: {', '.join(sorted(missing))}"
            )
        return df
    except pd.errors.EmptyDataError:
        raise InvalidTransactionError("The input CSV is empty or has no header.")
    except pd.errors.ParserError:
        raise InvalidTransactionError("Could not parse the input CSV.")
    except InvalidTransactionError:
        raise
    except Exception as e:
        raise InvalidTransactionError(f"Unexpected error reading the input CSV: {e}")
