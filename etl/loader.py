import os
import pandas as pd
from etl.errors import InvalidTransactionError

def save_to_csv(df: pd.DataFrame, path: str):
    try:
        parent = os.path.dirname(path)
        if parent:
            os.makedirs(parent, exist_ok=True)
        df.to_csv(path, index=False)
        print(f"Saved CSV: {path}")
    except Exception as e:
        raise InvalidTransactionError(f"Could not save output CSV: {e}") from e
