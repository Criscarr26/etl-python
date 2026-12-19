# Transaction ETL pipeline

A small **Extract, Transform, Load** pipeline in Python and pandas. It reads raw financial transactions
from a CSV, cleans them, converts every amount to US dollars and writes the clean rows and a summary by
transaction type.

## Problem

Raw transaction exports can contain missing fields, malformed dates, nonnumeric amounts, inconsistent transaction
labels, and mixed currencies. This project demonstrates a repeatable local cleanup and summary process.

The sample data (100 rows) is **synthetic** and deliberately dirty: missing amounts and currencies, mixed
upper and lower case, and labels in two languages. It does not represent real people, accounts or financial activity.

## What each stage does

| Stage | File | Responsibility |
|---|---|---|
| Extract | `etl/extractor.py` | Reads the CSV, checks the required columns and reports a missing or unreadable file |
| Transform | `etl/transformer.py` | Drops incomplete rows, invalid dates and non-positive amounts; unifies transaction types; converts DOP and EUR to USD |
| Load | `etl/loader.py` | Writes the clean rows and the summary (totals and averages by type) |

Errors in the input, the parsing, the transformation or the output stop the run with a message that says what to fix.

Exchange rates are fixed constants, used for demonstration, written as units of each currency per dollar: 60 DOP
and 0.91 EUR (1 EUR = 1.10 USD). Each amount is divided by its rate. Rows in other currencies are excluded. Pass
your own rates to `convert_currency(df, tasa={...})`.

## Structure

```text
main.py                  Pipeline entry point
etl/
  extractor.py           CSV reading and schema validation
  transformer.py         Cleaning, normalization, conversion, and summary
  loader.py              CSV output
  errors.py              Custom validation exception
data/
  transacciones.csv      Sample input
  transformadas.csv      Clean rows created by the pipeline
  resumen.csv            Summary created by the pipeline
tests/                   Tests of each stage and of the complete pipeline
```

## Run

Python 3.9 or newer:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate      macOS and Linux: source .venv/bin/activate
pip install -r requirements.txt
python main.py
```

Input: `data/transacciones.csv`, with the columns `id_transaccion`, `fecha`, `tipo`, `monto`, `moneda` and
`cliente_id`. Output: `data/transformadas.csv` (clean rows) and `data/resumen.csv` (total and average in USD by
type). Each run replaces those two files.

## Result with the sample data

54 of the 100 rows are valid:

| Type | Transactions | Total (USD) | Average (USD) |
|---|---|---|---|
| Depósito | 22 | 38,607.49 | 1,754.89 |
| Retiro | 18 | 23,818.20 | 1,323.23 |
| Transferencia | 14 | 14,870.17 | 1,062.16 |

## Tests

```bash
pip install -r requirements-dev.txt
python -m pytest -q
```

They cover row cleaning, label normalization, currency conversion, the summary, schema and path errors, invalid
rates, and the CSV output.

## Limitations

- Rates are fixed in code and must be changed for another scenario.
- Invalid rows are dropped; the pipeline does not write a file with the rejected rows.
- This is a local CSV example, not a production financial system.

## Next steps

- Read the rates and the input and output paths from a validated file or from the command line.
- Write the rejected rows and their count, so that the cleaning can be audited.

## License

MIT, see [LICENSE](LICENSE).
