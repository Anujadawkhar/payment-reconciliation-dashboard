import pandas as pd
import os

os.makedirs("sample_data", exist_ok=True)

platform_data = [
    ["TXN001", "C001", 100.00, "2026-03-30", "payment"],
    ["TXN002", "C002", 250.75, "2026-03-31", "payment"],
    ["TXN003", "C003", 499.99, "2026-03-31", "payment"],
    ["TXN004", "C004", 1000.00, "2026-03-31", "payment"],
    ["TXN005", "C005", 150.50, "2026-03-31", "refund"]
]

platform_df = pd.DataFrame(
    platform_data,
    columns=[
        "transaction_id",
        "customer_id",
        "amount",
        "transaction_date",
        "type"
    ]
)

platform_df.to_csv(
    "sample_data/platform_transactions.csv",
    index=False
)

print("platform_transactions.csv created successfully")

bank_data = [
    ["SET001", "TXN001", 100.00, "2026-03-31"],
    ["SET002", "TXN002", 250.74, "2026-03-31"],
    ["SET003", "TXN003", 499.99, "2026-04-01"],
    ["SET004", "TXN004", 1000.00, "2026-03-31"],
    ["SET005", "TXN004", 1000.00, "2026-03-31"]
]

bank_df = pd.DataFrame(
    bank_data,
    columns=[
        "settlement_id",
        "transaction_id",
        "settled_amount",
        "settlement_date"
    ]
)

bank_df.to_csv(
    "sample_data/bank_settlements.csv",
    index=False
)

print("bank_settlements.csv created successfully")