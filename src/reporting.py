# Reporting Module

from pathlib import Path
import pandas as pd


def save_csv_report(data, output_path):
    """Save a DataFrame as a CSV report."""

    if not isinstance(data, pd.DataFrame):
        raise TypeError("Expected a pandas DataFrame.")

    report_path = Path(output_path)

    report_path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    data.to_csv(report_path, index=False)

    return report_path


def save_text_report(content, output_path):
    """Save text content as a report."""

    if not isinstance(content, str):
        raise TypeError("Expected text content.")

    report_path = Path(output_path)

    report_path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    report_path.write_text(
        content,
        encoding="utf-8"
    )

    return report_path