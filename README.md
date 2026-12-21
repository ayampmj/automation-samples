# Automation Samples

Small, working samples of business automation.

## Python: CSV cleaner (`python-csv-cleaner.py`)
Trims whitespace, removes duplicate rows, normalizes dates (`2026/12/01`, `2026.12.02` → `2026-12-01`), and aggregates quantity and amount by date and product.

```bash
python3 python-csv-cleaner.py input.csv output.csv
```

## Google Apps Script: form to sheet (`gas-form-to-sheet.gs`)
On form submit, aggregates responses by date and category into a summary sheet.

## Excel: sales summary (`excel-sales-summary.xlsx`)
Line amounts, totals, and per-product `SUMIF` aggregation with live formulas.
