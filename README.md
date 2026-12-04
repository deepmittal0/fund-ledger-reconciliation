# Fund Ledger Reconciliation & Exception Tracker

Compares two synthetic ledger extracts by transaction ID and amount, classifies breaks, and reports exception ageing.

## Run
```bash
python -m pip install -r requirements.txt
python src/reconcile.py
```
Outputs `reports/reconciliation.csv` and `reports/summary.json`. This is an educational demo, not a financial control system.

## Worked example

Measure signed ledger differences for paired entries. Run the example from the repository root using Python 3. It uses the standard library and opens an in-memory database.

```sh
python example/run.py
```

### Expected output

```text
transaction_id | difference_cents
T2 | 30
T1 | 0
```

Change the synthetic observations in [fixture.sql](example/fixture.sql), then rerun to see how the result changes. The calculation and ordering are in [report.sql](example/report.sql).

[Watch the illustrated example (MP4)](example/walkthrough.mp4)
