import pandas as pd

platform_df = pd.read_csv("sample_data/platform_transactions.csv")
bank_df = pd.read_csv("sample_data/bank_settlements.csv")

platform_df["transaction_date"] = pd.to_datetime(platform_df["transaction_date"])
bank_df["settlement_date"] = pd.to_datetime(bank_df["settlement_date"])

merged_df = pd.merge(
    platform_df,
    bank_df,
    on="transaction_id",
    how="left"
)

issues = []

for index, row in merged_df.iterrows():
    current_issues = []

    # Missing settlement
    if pd.isnull(row["settlement_id"]):
        current_issues.append("Missing bank settlement")

    # Settlement in next month
    if pd.notnull(row["settlement_date"]):
        if row["transaction_date"].month != row["settlement_date"].month:
            current_issues.append("Settlement in following month")

    # Minor rounding mismatch
    if pd.notnull(row["settled_amount"]):
        difference = abs(row["amount"] - row["settled_amount"])

        if difference > 0 and difference <= 0.05:
            current_issues.append("Minor rounding mismatch")

    # Duplicate settlement record
    duplicate_count = bank_df[
        bank_df["transaction_id"] == row["transaction_id"]
    ].shape[0]

    if duplicate_count > 1:
        current_issues.append("Duplicate settlement record")

    # Refund without original transaction
    if row["type"] == "refund":
        payment_exists = platform_df[
            (platform_df["customer_id"] == row["customer_id"]) &
            (platform_df["type"] == "payment")
        ].shape[0]

        if payment_exists == 0:
            current_issues.append("Refund without original transaction")

    # Add issue row
    if len(current_issues) > 0:
        issues.append({
            "transaction_id": row["transaction_id"],
            "customer_id": row["customer_id"],
            "issue": ", ".join(current_issues)
        })

issues_df = pd.DataFrame(issues)

print("\nDetected Issues:\n")
print(issues_df)

issues_df.to_csv("output/reconciliation_report.csv", index=False)

print("\nReport saved successfully inside output folder")