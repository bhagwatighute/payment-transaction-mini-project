# KPI Calculation Module

import pandas as pd


def calculate_transaction_kpis(df):
    """Calculate overall transaction KPIs."""

    status = (
        df["transaction_status"]
        .astype("string").str.strip().str.upper()
    )

    eligible = status.isin(["SUCCESS", "FAILED"])

    total_eligible = eligible.sum()
    success = status.eq("SUCCESS").sum()
    failed = status.eq("FAILED").sum()

    unique_customers = df["customer_id"].nunique()

    kpis = {
        "total_transactions": len(df),
        "unique_transaction_ids": df["transaction_id"].nunique(),
        "successful_transactions": success,
        "failed_transactions": failed,
        "pending_transactions": status.eq("PENDING").sum(),
        "reversed_transactions": status.eq("REVERSED").sum(),
        "timeout_transactions": status.eq("TIMEOUT").sum(),
        "success_rate_%": round(success / total_eligible * 100, 2)
        if total_eligible else 0,
        "failure_rate_%": round(failed / total_eligible * 100, 2)
        if total_eligible else 0,
        "unique_customers": unique_customers,
        "transactions_per_customer": round(
            df["customer_id"].notna().sum() / unique_customers, 2
        ) if unique_customers else 0
    }

    return pd.DataFrame(
        list(kpis.items()),
        columns=["metric", "value"]
    )


def calculate_amount_kpis(df):
    """Calculate transaction amounts separately by currency."""

    data = df.copy()
    data["amount"] = pd.to_numeric(data["amount"], errors="coerce")
    data["currency"] = (
        data["currency"].astype("string").str.strip().str.upper()
    ).fillna("Missing")

    return data.groupby("currency", dropna=False).agg(
        transaction_count=("amount", "count"),
        total_amount=("amount", "sum"),
        average_amount=("amount", "mean"),
        median_amount=("amount", "median")
    ).round(2).reset_index()


def calculate_failure_rate(df, group_column):
    """Calculate failure rate by payment method, gateway or channel."""

    data = df.copy()

    data["status"] = (
        data["transaction_status"]
        .astype("string").str.strip().str.upper()
    )

    data = data[data["status"].isin(["SUCCESS", "FAILED"])].copy()

    data[group_column] = (
        data[group_column]
        .astype("string").str.strip().fillna("Missing")
    )

    summary = data.groupby(group_column, dropna=False).agg(
        total_transactions=("status", "size"),
        failed_transactions=("status", lambda x: x.eq("FAILED").sum())
    ).reset_index()

    summary["failure_rate_%"] = (
        summary["failed_transactions"] /
        summary["total_transactions"] * 100
    ).round(2)

    return summary.sort_values("failure_rate_%", ascending=False)