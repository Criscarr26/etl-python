import pandas as pd
import pytest

from etl.errors import InvalidTransactionError
from etl.extractor import read_csv
from etl.loader import save_to_csv
from etl.transformer import TransactionTransformer, generate_summary


def test_pipeline_cleans_normalizes_converts_and_summarizes():
    source = pd.DataFrame(
        [
            {"id_transaccion": "a", "fecha": "2025-01-01", "tipo": "deposito", "monto": "60", "moneda": "dop", "cliente_id": 1},
            {"id_transaccion": "b", "fecha": "bad", "tipo": "retiro", "monto": 20, "moneda": "USD", "cliente_id": 2},
            {"id_transaccion": "c", "fecha": "2025-01-03", "tipo": "depósito", "monto": 10, "moneda": "USD", "cliente_id": 3},
            {"id_transaccion": "d", "fecha": "2025-01-04", "tipo": "retiro", "monto": 5, "moneda": "CAD", "cliente_id": 4},
        ]
    )
    transformer = TransactionTransformer()

    cleaned = transformer.clean_data(source)
    normalized = transformer.normalize_tipo(cleaned)
    converted = transformer.convert_currency(normalized)
    summary = generate_summary(converted)

    assert len(converted) == 2
    assert converted["tipo"].tolist() == ["Depósito", "Depósito"]
    assert converted["monto_usd"].tolist() == [1.0, 10.0]
    assert summary.loc[0, "total_usd"] == 11.0


def test_clean_data_drops_missing_nonpositive_and_invalid_values():
    frame = pd.DataFrame(
        [
            {"id_transaccion": "ok", "fecha": "2025-01-01", "tipo": "retiro", "monto": 1, "moneda": "USD", "cliente_id": 1},
            {"id_transaccion": "bad", "fecha": "2025-01-01", "tipo": "retiro", "monto": 0, "moneda": "USD", "cliente_id": 1},
        ]
    )
    assert TransactionTransformer().clean_data(frame)["id_transaccion"].tolist() == ["ok"]


def test_read_csv_rejects_missing_columns(tmp_path):
    path = tmp_path / "wrong.csv"
    path.write_text("id_transaccion,monto\na,2\n", encoding="utf-8")
    with pytest.raises(InvalidTransactionError, match="missing required columns"):
        read_csv(str(path))


def test_read_csv_reports_missing_path(tmp_path):
    with pytest.raises(FileNotFoundError, match="does not exist"):
        read_csv(str(tmp_path / "missing.csv"))


def test_loader_accepts_filename_without_parent_directory(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    save_to_csv(pd.DataFrame({"value": [3]}), "output.csv")
    assert pd.read_csv("output.csv")["value"].tolist() == [3]


def test_currency_rates_must_be_positive():
    frame = pd.DataFrame({"moneda": ["USD"], "monto": [1]})
    with pytest.raises(InvalidTransactionError, match="positive numbers"):
        TransactionTransformer().convert_currency(frame, {"USD": 0})
