# Library Book Borrowing & Fine Calculation Engine

## Objective
Process library borrow records, validate data, and calculate late return fines.

## Rules
- Book must exist
- Dates must be valid
- Borrow duration allowed = 5 days
- Fine per day = Rs.20
## Features
- Fine calculation
- Invalid data validation
- CSV report generation
- Unit testing

## Outputs
1. fine_report.csv
2. book_usage_summary.csv

## Run Project

```bash
python src/library_engine.py