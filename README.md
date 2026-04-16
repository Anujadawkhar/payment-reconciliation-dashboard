# Payment Reconciliation Dashboard

This project compares platform transaction records with bank settlement records and identifies mismatches.

## Features

- Missing bank settlement detection
- Settlement in following month detection
- Minor rounding mismatch detection
- Duplicate settlement record detection
- Refund without original transaction detection

## Technologies Used

- Python
- Pandas
- Streamlit

## Project Structure

```text
payment-reconciliation/
│
├── app.py
├── generate_data.py
├── reconcile.py
├── requirements.txt
├── README.md
├── sample_data/
│   ├── platform_transactions.csv
│   └── bank_settlements.csv
└── output/
    └── reconciliation_report.csv

## Assumptions

1. Platform records transactions instantly.
2. Bank settlements may happen 1–2 days later.
3. Amount differences up to 0.05 are treated as rounding mismatches.
4. Duplicate transaction IDs in bank records are treated as duplicate settlements.
5. Refunds should have an original payment transaction.

How To Run
Install dependencies: pip install pandas streamlit matplotlib
Generate sample data: python generate_data.py
Run reconciliation logic: python reconcile.py
Run dashboard: python -m streamlit run app.py

## Test Cases

### Test Case 1
Platform Amount = 250.75  
Bank Amount = 250.74  

Expected Result: Minor rounding mismatch

### Test Case 2
Transaction Date = 2026-03-31  
Settlement Date = 2026-04-01  

Expected Result: Settlement in following month

### Test Case 3
Same transaction appears twice in bank records.  

Expected Result: Duplicate settlement record

### Test Case 4
Transaction exists in platform data but not in bank data.  

Expected Result: Missing bank settlement

### Test Case 5
Refund exists without original payment transaction.  

Expected Result: Refund without original transaction

## Production Risks

1. Matching only by transaction_id may fail if IDs are inconsistent across systems.
2. Refund detection based only on customer_id may produce false positives.
3. Small rounding thresholds may incorrectly classify legitimate bank fees as mismatches.