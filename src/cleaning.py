# Data Cleaning Module

import pandas as pd


def clean_transactions(df):
    """Clean transaction data without modifying the original."""

    cleaned_df = df.copy()

    # Standardize text columns
    text_columns = cleaned_df.select_dtypes(
        include=["object", "string"]
    ).columns

    for column in text_columns:
        cleaned_df[column] = (
            cleaned_df[column]
            .astype("string")
            .str.strip()
            .replace("", pd.NA)
        )

    # Standardize categorical values
    for column in ["transaction_status", "currency", "payment_method"]:
        if column in cleaned_df.columns:
            cleaned_df[column] = cleaned_df[column].str.upper()

    # Convert timestamp
    if "transaction_timestamp" in cleaned_df.columns:
        cleaned_df["transaction_timestamp"] = pd.to_datetime(
            cleaned_df["transaction_timestamp"],
            errors="coerce"
        )

    # Convert numeric columns
    numeric_columns = [
        "amount",
        "customer_age",
        "account_age_days",
        "transaction_fee",
        "device_trust_score",
        "previous_24h_txn_count",
        "chargeback_history_count",
        "merchant_risk_score"
    ]

    for column in numeric_columns:
        if column in cleaned_df.columns:
            cleaned_df[column] = pd.to_numeric(
                cleaned_df[column], errors="coerce"
            )

    return cleaned_df