# Transaction ETL pipeline

A small **Extract, Transform, Load** pipeline in Python and pandas. It reads raw financial transactions
from a CSV, cleans them, converts every amount to US dollars and writes a summary by transaction type.

The sample data (100 rows) is **synthetic** and deliberately dirty: missing amounts and currencies, mixed
upper and lower case, and labels in two languages.

## What each stage does

| Stage | File | Responsibility |
|---|---|---|
| Extract | `etl/extractor.py` | Reads the CSV and reports a missing or unreadable file |
| Transform | `etl/transformer.py` | Drops incomplete rows, invalid dates and non-positive amounts; unifies transaction types; converts DOP and EUR to USD |
| Load | `etl/loader.py` | Writes the clean rows and the summary |

Exchange rates are fixed constants, used for demonstration: 60 DOP and 0.91 EUR per dollar. Pass your own
to `convert_currency(df, tasa={...})`.

## Run

```bash
pip install -r requirements.txt
python main.py
```

Input: `data/transacciones.csv`. Output: `data/transformadas.csv` (clean rows) and `data/resumen.csv`
(total and average in USD by type).

## Tests

```bash
pip install pytest
python -m pytest -q
```

They cover row cleaning, label normalization, currency conversion and the summary.

## License

MIT, see [LICENSE](LICENSE).
