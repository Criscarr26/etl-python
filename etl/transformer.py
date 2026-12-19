import pandas as pd
from etl.errors import InvalidTransactionError

class TransactionTransformer:
    def clean_data(self, df: pd.DataFrame) -> pd.DataFrame:
        try:
            df = df.dropna(subset=["id_transaccion", "fecha", "tipo", "monto", "moneda", "cliente_id"])
            df["fecha"] = pd.to_datetime(df["fecha"], errors="coerce")
            df = df.dropna(subset=["fecha"])
            df["monto"] = pd.to_numeric(df["monto"], errors="coerce")
            df = df.dropna(subset=["monto"])
            df = df[df["monto"] > 0]
            return df
        except Exception as e:
            raise InvalidTransactionError(f"Error al limpiar los datos: {str(e)}")

    def normalize_tipo(self, df: pd.DataFrame) -> pd.DataFrame:
        try:
            df["tipo"] = df["tipo"].str.strip().str.lower()
            tipo_map = {
                "retiro": "Retiro",
                "deposito": "Depósito",
                "depósito": "Depósito",
                "deposit": "Depósito",
                "transferencia": "Transferencia"
            }
            df["tipo"] = df["tipo"].map(tipo_map).fillna("Otro")
            return df
        except Exception as e:
            raise InvalidTransactionError(f"Error al normalizar la columna 'tipo': {str(e)}")

    def convert_currency(self, df: pd.DataFrame, tasa=None) -> pd.DataFrame:
        try:
            if tasa is None:
                # Units of each currency per 1 USD (1 EUR = 1.10 USD)
                tasa = {"USD": 1, "DOP": 60, "EUR": 1 / 1.1}
            if not tasa or any(not isinstance(rate, (int, float)) or rate <= 0 for rate in tasa.values()):
                raise InvalidTransactionError("Currency rates must be positive numbers.")
            df["moneda"] = df["moneda"].str.strip().str.upper()
            df = df[df["moneda"].isin(tasa.keys())]
            df["monto_usd"] = df.apply(lambda row: row["monto"] / tasa[row["moneda"]], axis=1)
            return df
        except InvalidTransactionError:
            raise
        except Exception as e:
            raise InvalidTransactionError(f"Currency conversion failed: {e}") from e

def generate_summary(df: pd.DataFrame) -> pd.DataFrame:
    try:
        resumen = df.groupby("tipo")["monto_usd"].agg(["sum", "mean"]).reset_index()
        resumen.columns = ["tipo", "total_usd", "promedio_usd"]
        return resumen
    except Exception as e:
        raise InvalidTransactionError(f"Error al generar resumen: {str(e)}")
