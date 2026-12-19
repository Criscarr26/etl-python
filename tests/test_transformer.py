import pandas as pd
import pytest

from etl.transformer import TransactionTransformer, generate_summary


def row(**changes):
    base = {"id_transaccion": "a", "fecha": "2025-07-06", "tipo": "retiro",
            "monto": "100", "moneda": "USD", "cliente_id": "1"}
    return {**base, **changes}


def test_clean_data_drops_invalid_rows():
    df = pd.DataFrame([row(), row(monto=None), row(monto="-5"), row(monto="abc"), row(fecha="not a date")])
    assert len(TransactionTransformer().clean_data(df)) == 1


def test_normalize_tipo_unifies_labels():
    df = pd.DataFrame([row(tipo=" RETIRO "), row(tipo="deposit"), row(tipo="unknown")])
    assert list(TransactionTransformer().normalize_tipo(df)["tipo"]) == ["Retiro", "Depósito", "Otro"]


@pytest.mark.parametrize("currency, expected", [("USD", 100), ("dop", 100 / 60), ("EUR", 110)])
def test_convert_currency_to_usd(currency, expected):
    df = pd.DataFrame([row(monto=100.0, moneda=currency)])
    assert TransactionTransformer().convert_currency(df)["monto_usd"].iloc[0] == pytest.approx(expected)


def test_summary_totals_and_averages():
    df = pd.DataFrame({"tipo": ["Retiro", "Retiro"], "monto_usd": [10.0, 30.0]})
    summary = generate_summary(df).iloc[0]
    assert (summary["total_usd"], summary["promedio_usd"]) == (40.0, 20.0)
