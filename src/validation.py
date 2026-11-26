# Data Validation Module

import pandas as pd
import ipaddress


def validate_transactions(df):
    """Validate payment transaction data using business rules."""

    validation_results = []

    def add_check(name, condition, note):
        affected = int(condition.fillna(False).sum())

        validation_results.append({
            "validation_check": name,
            "affected_records": affected,
            "result": "PASS" if affected == 0 else "REVIEW",
            "note": note
        })

    # Duplicate transaction IDs
    ids = df["transaction_id"].astype("string").str.strip()

    add_check(
        "Duplicate Transaction IDs",
        ids.notna() & ids.duplicated(keep=False),
        "Repeated transaction IDs require investigation."
    )

    # Invalid timestamps
    dates = pd.to_datetime(
        df["transaction_timestamp"], errors="coerce"
    )

    add_check(
        "Invalid Timestamps",
        df["transaction_timestamp"].notna() & dates.isna(),
        "Invalid date values require review."
    )

    add_check(
        "Missing Timestamps",
        df["transaction_timestamp"].isna(),
        "Missing transaction dates affect time-based analysis."
    )

    # Transaction status validation
    status = df["transaction_status"].astype("string").str.strip().str.upper()

    add_check(
        "Invalid Transaction Status",
        status.isna() | ~status.isin(
            ["SUCCESS", "FAILED", "PENDING", "REVERSED", "TIMEOUT"]
        ),
        "Check unsupported or missing transaction statuses."
    )

    # Payment method validation
    methods = df["payment_method"].astype("string").str.strip().str.upper()

    add_check(
        "Unsupported Payment Methods",
        methods.notna() & ~methods.isin([
            "UPI", "IMPS", "NEFT", "RTGS", "WALLET",
            "CREDIT CARD", "DEBIT CARD", "NET BANKING"
        ]),
        "Review unsupported payment methods."
    )

    # Currency validation
    currency = df["currency"].astype("string").str.strip().str.upper()

    add_check(
        "Unsupported Currencies",
        currency.isna() | ~currency.isin(
            ["AED", "EUR", "GBP", "INR", "USD"]
        ),
        "Review unsupported or missing currencies."
    )

    # Amount validation
    amount = pd.to_numeric(df["amount"], errors="coerce")

    add_check(
        "Missing or Invalid Amounts",
        amount.isna(),
        "Transaction amounts require verification."
    )

    add_check(
        "Non-positive Amounts for Review",
        amount.notna() & (amount <= 0),
        "Review negative or zero amounts using transaction type."
    )

    # Transaction fee validation
    fee = pd.to_numeric(df["transaction_fee"], errors="coerce")

    add_check(
        "Negative Transaction Fees",
        fee < 0,
        "Negative fees require investigation."
    )

    # Device trust score validation
    device_score = pd.to_numeric(
        df["device_trust_score"], errors="coerce"
    )

    add_check(
        "Device Trust Score Range",
        device_score.notna() &
        ~device_score.between(0, 1),
        "Expected device trust score range is 0 to 1."
    )

    # Merchant risk score validation
    merchant_score = pd.to_numeric(
        df["merchant_risk_score"], errors="coerce"
    )

    add_check(
        "Merchant Risk Score Range",
        merchant_score.notna() &
        ~merchant_score.between(0, 100),
        "Expected merchant risk score range is 0 to 100."
    )

    # Customer age validation
    age = pd.to_numeric(df["customer_age"], errors="coerce")

    add_check(
        "Unreasonable Customer Age",
        age.notna() & ((age < 0) | (age > 100)),
        "Review customer ages outside 0 to 100."
    )

    # Negative account age
    account_age = pd.to_numeric(
        df["account_age_days"], errors="coerce"
    )

    add_check(
        "Negative Account Age",
        account_age < 0,
        "Account age cannot be negative."
    )

    # Negative transaction counts
    for column in [
        "previous_24h_txn_count",
        "chargeback_history_count"
    ]:
        values = pd.to_numeric(df[column], errors="coerce")

        add_check(
            f"Negative {column}",
            values < 0,
            "Transaction counts cannot be negative."
        )

    # IP address validation
    def invalid_ip(value):
        if pd.isna(value) or not str(value).strip():
            return False

        try:
            ipaddress.ip_address(str(value).strip())
            return False
        except ValueError:
            return True

    add_check(
        "Malformed IP Addresses",
        df["ip_address"].apply(invalid_ip),
        "Review incorrectly formatted IP addresses."
    )

    # Failure reason consistency
    reason = df["failure_reason"].astype("string").str.strip()
    reason = reason.replace("", pd.NA)

    mismatch = (
        (status.isin(["FAILED", "TIMEOUT"]) & reason.isna()) |
        (status.eq("SUCCESS") & reason.notna())
    ).fillna(False)

    add_check(
        "Status and Failure Reason Mismatch",
        mismatch,
        "Investigate inconsistent transaction statuses and reasons."
    )

    return pd.DataFrame(validation_results)