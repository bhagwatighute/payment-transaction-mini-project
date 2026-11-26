# Data Profiling Module

import pandas as pd


def profile_columns(df):
    """Generate column-wise profiling summary."""

    return pd.DataFrame({
        "column_name": df.columns,
        "data_type": df.dtypes.astype(str).values,
        "missing_count": df.isna().sum().values,
        "missing_percentage": (df.isna().mean() * 100).round(2).values,
        "unique_values": df.nunique().values
    })


def numerical_summary(df):
    """Generate numerical summary."""

    return df.select_dtypes(include="number").describe().T


def categorical_summary(df):
    """Generate categorical summary."""

    results = []

    for column in df.select_dtypes(include=["object", "category"]).columns:
        counts = df[column].value_counts(dropna=True)

        results.append({
            "column_name": column,
            "unique_values": df[column].nunique(),
            "most_frequent_value": counts.index[0] if not counts.empty else None,
            "frequency": counts.iloc[0] if not counts.empty else 0,
            "missing_count": df[column].isna().sum()
        })

    return pd.DataFrame(results)