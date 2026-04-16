import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Payment Reconciliation Dashboard",
    layout="wide"
)

platform_df = pd.read_csv("sample_data/platform_transactions.csv")
bank_df = pd.read_csv("sample_data/bank_settlements.csv")
report_df = pd.read_csv("output/reconciliation_report.csv")

st.title("Payment Reconciliation Dashboard")
st.write("Compare platform transactions with bank settlement records and identify mismatches.")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total Platform Transactions", len(platform_df))

with col2:
    st.metric("Total Bank Settlements", len(bank_df))

with col3:
    st.metric("Total Issues Found", len(report_df))

st.divider()

st.subheader("Platform Transactions")
st.dataframe(platform_df, use_container_width=True)

st.subheader("Bank Settlements")
st.dataframe(bank_df, use_container_width=True)

st.subheader("Detected Issues")
st.dataframe(report_df, use_container_width=True)

st.subheader("Issue Count")

issue_counts = report_df["issue"].value_counts()
st.bar_chart(issue_counts)