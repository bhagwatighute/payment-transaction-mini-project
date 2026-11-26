# ============================================================
# PAYMENT TRANSACTION KAFKA STREAMING AND ANALYTICS
# Complete Standalone Application
# ============================================================

from pathlib import Path
from datetime import datetime
import json
import time
import uuid

import pandas as pd
import numpy as np

from confluent_kafka import Producer, Consumer
from confluent_kafka.admin import AdminClient, NewTopic


# ============================================================
# 1. PROJECT CONFIGURATION
# ============================================================

BASE_DIR = Path(__file__).resolve().parent

DATA_FILE = (
    BASE_DIR
    / "data"
    / "processed"
    / "cleaned_transactions.csv"
)

OUTPUT_DIR = (
    BASE_DIR
    / "outputs"
    / "kafka_main_application"
)

KAFKA_BOOTSTRAP_SERVERS = "localhost:9092"

# Generate a unique topic for every application execution
RUN_ID = (
    datetime.now().strftime("%Y%m%d-%H%M%S")
    + "-"
    + uuid.uuid4().hex[:4]
)

KAFKA_TOPIC = f"payment-transactions-main-{RUN_ID}"

RISK_COLUMNS = [
    "merchant_risk_score",
    "device_trust_score",
    "chargeback_history_count"
]

REQUIRED_COLUMNS = [
    "transaction_id",
    "amount",
    "currency",
    "payment_method",
    "transaction_status",
    "merchant_risk_score",
    "device_trust_score",
    "chargeback_history_count"
]


# ============================================================
# 2. LOAD AND VALIDATE DATASET
# ============================================================

def load_dataset():

    print("\n[1] LOADING PAYMENT TRANSACTION DATASET")
    print("-" * 55)

    if not DATA_FILE.is_file():
        raise FileNotFoundError(
            f"Dataset not found: {DATA_FILE}"
        )

    df = pd.read_csv(DATA_FILE)

    missing_columns = [
        column
        for column in REQUIRED_COLUMNS
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Required columns missing: {missing_columns}"
        )

    if df.empty:
        raise ValueError("Dataset is empty.")

    if df["transaction_id"].isna().any():
        raise ValueError("Missing transaction IDs detected.")

    if df["transaction_id"].duplicated().any():
        raise ValueError("Duplicate transaction IDs detected.")

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    print("Dataset Loaded Successfully!")
    print("Total Transactions:", len(df))
    print("Dataset Shape:", df.shape)

    return df


# ============================================================
# 3. JSON VALUE CONVERSION
# ============================================================

def make_json_safe(value):

    if value is None or value is pd.NA:
        return None

    if isinstance(value, (pd.Timestamp, datetime)):
        return value.isoformat()

    if pd.isna(value):
        return None

    if isinstance(value, np.generic):
        return value.item()

    return value


# ============================================================
# 4. CREATE KAFKA TOPIC
# ============================================================

def create_kafka_topic():

    print("\n[2] CREATING KAFKA TOPIC")
    print("-" * 55)

    admin = AdminClient({
        "bootstrap.servers": KAFKA_BOOTSTRAP_SERVERS
    })

    topic = NewTopic(
        topic=KAFKA_TOPIC,
        num_partitions=1,
        replication_factor=1
    )

    futures = admin.create_topics([topic])

    for topic_name, future in futures.items():

        future.result(timeout=30)

        print("Topic Created:", topic_name)

    return KAFKA_TOPIC


# ============================================================
# 5. KAFKA PRODUCER
# ============================================================

def publish_transactions(df):

    print("\n[3] STARTING KAFKA PRODUCER")
    print("-" * 55)

    delivery_stats = {
        "delivered": 0,
        "failed": 0
    }

    delivery_errors = []

    def delivery_report(error, message):

        if error is not None:
            delivery_stats["failed"] += 1
            delivery_errors.append(str(error))

        else:
            delivery_stats["delivered"] += 1

    producer = Producer({
        "bootstrap.servers": KAFKA_BOOTSTRAP_SERVERS,
        "client.id": "payment-main-producer",
        "acks": "all",
        "enable.idempotence": True
    })

    total_messages = len(df)

    for index, record in enumerate(
        df.to_dict(orient="records"),
        start=1
    ):

        clean_record = {
            column: make_json_safe(value)
            for column, value in record.items()
        }

        message_key = str(clean_record["transaction_id"])

        message_value = json.dumps(
            clean_record,
            allow_nan=False
        )

        # Handle producer queue capacity
        while True:
            try:
                producer.produce(
                    topic=KAFKA_TOPIC,
                    key=message_key,
                    value=message_value,
                    callback=delivery_report
                )
                break

            except BufferError:
                producer.poll(0.5)

        producer.poll(0)

        # Simulate transaction arrival intervals
        time.sleep(0.01)

        if index % 100 == 0 or index == total_messages:
            print(
                f"Messages Submitted: "
                f"{index}/{total_messages}"
            )

    remaining = producer.flush(120)

    delivery_stats["remaining"] = remaining

    print("\nKAFKA PRODUCER SUMMARY")
    print("-" * 55)

    print("Total Messages:", total_messages)
    print("Successfully Delivered:", delivery_stats["delivered"])
    print("Failed Messages:", delivery_stats["failed"])
    print("Remaining Messages:", remaining)

    if delivery_errors:
        print("\nDelivery Errors:")
        for error in delivery_errors[:5]:
            print(error)

    return delivery_stats


# ============================================================
# 6. KAFKA CONSUMER
# ============================================================

def consume_transactions(expected_messages):

    print("\n[4] STARTING KAFKA CONSUMER")
    print("-" * 55)

    consumer = Consumer({
        "bootstrap.servers": KAFKA_BOOTSTRAP_SERVERS,
        "group.id": f"{KAFKA_TOPIC}-consumer",
        "auto.offset.reset": "earliest",
        "enable.auto.commit": False
    })

    received_records = []
    invalid_messages = []

    processed_count = 0
    start_time = time.time()

    consumer.subscribe([KAFKA_TOPIC])

    try:

        while processed_count < expected_messages:

            if time.time() - start_time > 180:
                print("Consumer timeout reached.")
                break

            message = consumer.poll(1.0)

            if message is None:
                continue

            if message.error():
                print("Consumer Error:", message.error())
                continue

            processed_count += 1

            try:

                transaction = json.loads(
                    message.value().decode("utf-8")
                )

                if not isinstance(transaction, dict):
                    raise ValueError(
                        "Transaction message is not a JSON object."
                    )

                received_records.append(transaction)

            except (
                UnicodeDecodeError,
                json.JSONDecodeError,
                ValueError
            ) as error:

                invalid_messages.append(str(error))

            if (
                processed_count % 100 == 0
                or processed_count == expected_messages
            ):

                print(
                    f"Messages Consumed: "
                    f"{processed_count}/{expected_messages}"
                )

    finally:

        try:
            consumer.close()
            print("\nConsumer Closed Successfully!")

        except TypeError as error:
            print("Consumer Cleanup Warning:", error)

    print("\nKAFKA CONSUMER SUMMARY")
    print("-" * 55)

    print("Expected Messages:", expected_messages)
    print("Messages Processed:", processed_count)
    print("Valid Transactions:", len(received_records))
    print("Invalid Messages:", len(invalid_messages))

    return received_records, invalid_messages, processed_count


# ============================================================
# 7. PAYMENT TRANSACTION ANALYTICS
# ============================================================

def generate_analytics(stream_df):

    print("\n[5] GENERATING PAYMENT ANALYTICS")
    print("-" * 55)

    analytics_df = stream_df.copy()

    # Standardize reporting categories
    for column in [
        "transaction_status",
        "payment_method",
        "currency"
    ]:

        analytics_df[column] = (
            analytics_df[column]
            .fillna("MISSING")
            .astype(str)
            .str.strip()
            .str.upper()
        )

    analytics_df["amount"] = pd.to_numeric(
        analytics_df["amount"],
        errors="coerce"
    )

    # Transaction status summary
    status_summary = (
        analytics_df["transaction_status"]
        .value_counts()
        .rename_axis("transaction_status")
        .reset_index(name="transaction_count")
    )

    # Payment method summary
    payment_summary = (
        analytics_df["payment_method"]
        .value_counts()
        .rename_axis("payment_method")
        .reset_index(name="transaction_count")
    )

    # Currency-wise amount summary
    currency_summary = (
        analytics_df.groupby("currency")
        .agg(
            transaction_count=("transaction_id", "count"),
            valid_amount_records=("amount", "count"),
            total_amount=("amount", "sum"),
            average_amount=("amount", "mean")
        )
        .reset_index()
        .round(2)
    )

    print("Total Transactions:", len(analytics_df))

    print(
        "SUCCESS Transactions:",
        (analytics_df["transaction_status"] == "SUCCESS").sum()
    )

    print(
        "FAILED Transactions:",
        (analytics_df["transaction_status"] == "FAILED").sum()
    )

    print(
        "Missing Amounts:",
        analytics_df["amount"].isna().sum()
    )

    print("\nTRANSACTION STATUS SUMMARY")
    print(status_summary.to_string(index=False))

    print("\nPAYMENT METHOD SUMMARY")
    print(payment_summary.to_string(index=False))

    print("\nCURRENCY-WISE AMOUNT SUMMARY")
    print(currency_summary.to_string(index=False))

    return (
        analytics_df,
        status_summary,
        payment_summary,
        currency_summary
    )


# ============================================================
# 8. RISK MONITORING
# ============================================================

def monitor_risk(stream_df):

    print("\n[6] STARTING RISK MONITORING")
    print("-" * 55)

    risk_df = stream_df.copy()

    # Convert risk fields into numeric values
    for column in RISK_COLUMNS:

        risk_df[column] = pd.to_numeric(
            risk_df[column],
            errors="coerce"
        )

    # Identify risk indicators
    risk_df["high_merchant_risk"] = (
        risk_df["merchant_risk_score"] >= 70
    )

    risk_df["low_device_trust"] = (
        risk_df["device_trust_score"] <= 0.251
    )

    risk_df["chargeback_flag"] = (
        risk_df["chargeback_history_count"] > 0
    )

    indicator_columns = [
        "high_merchant_risk",
        "low_device_trust",
        "chargeback_flag"
    ]

    risk_df["risk_indicator_count"] = (
        risk_df[indicator_columns].sum(axis=1)
    )

    # Identify incomplete risk records
    missing_risk_mask = (
        risk_df[RISK_COLUMNS].isna().any(axis=1)
    )

    # Assign risk categories
    risk_df["risk_level"] = "Normal"

    risk_df.loc[
        risk_df["risk_indicator_count"] == 1,
        "risk_level"
    ] = "Review"

    risk_df.loc[
        risk_df["risk_indicator_count"] >= 2,
        "risk_level"
    ] = "High"

    # Incomplete data takes priority over other classifications
    risk_df.loc[
        missing_risk_mask,
        "risk_level"
    ] = "Data Incomplete"

    # Generate risk reasons
    reason_labels = {
        "high_merchant_risk": "High Merchant Risk",
        "low_device_trust": "Low Device Trust",
        "chargeback_flag": "Previous Chargeback"
    }

    risk_df["risk_reason"] = risk_df.apply(
        lambda row: ", ".join(
            label
            for column, label in reason_labels.items()
            if row[column]
        ),
        axis=1
    )

    risk_df.loc[
        missing_risk_mask & (risk_df["risk_reason"] == ""),
        "risk_reason"
    ] = "Missing Risk Data"

    risk_df.loc[
        missing_risk_mask & (risk_df["risk_reason"] != ""),
        "risk_reason"
    ] += ", Missing Risk Data"

    # Extract flagged and incomplete transactions
    flagged_transactions = risk_df[
        risk_df["risk_indicator_count"] > 0
    ].copy()

    incomplete_records = risk_df[
        missing_risk_mask
    ].copy()

    # Generate risk summary
    risk_summary = (
        risk_df["risk_level"]
        .value_counts()
        .reindex(
            ["High", "Review", "Normal", "Data Incomplete"],
            fill_value=0
        )
        .rename_axis("risk_level")
        .reset_index(name="transaction_count")
    )

    print("Total Transactions:", len(risk_df))
    print("High Risk:", (risk_df["risk_level"] == "High").sum())
    print("Review:", (risk_df["risk_level"] == "Review").sum())
    print("Normal:", (risk_df["risk_level"] == "Normal").sum())
    print("Data Incomplete:", len(incomplete_records))
    print("Flagged Transactions:", len(flagged_transactions))

    print("\nRISK LEVEL SUMMARY")
    print(risk_summary.to_string(index=False))

    return (
        risk_df,
        risk_summary,
        flagged_transactions,
        incomplete_records
    )


# ============================================================
# 9. ORIGINAL DATASET VS KAFKA COMPARISON
# ============================================================

def compare_datasets(original_df, streamed_df):

    print("\n[7] COMPARING ORIGINAL AND KAFKA DATA")
    print("-" * 55)

    original = original_df.copy()
    streamed = streamed_df.copy()

    # Standardize transaction IDs for matching
    original["_comparison_id"] = (
        original["transaction_id"]
        .astype("string")
        .str.strip()
    )

    streamed["_comparison_id"] = (
        streamed["transaction_id"]
        .astype("string")
        .str.strip()
    )

    original_missing = int(
        original["_comparison_id"].isna().sum()
    )

    kafka_missing = int(
        streamed["_comparison_id"].isna().sum()
    )

    original_duplicates = int(
        original["_comparison_id"].duplicated().sum()
    )

    kafka_duplicates = int(
        streamed["_comparison_id"].duplicated().sum()
    )

    if (
        original_missing
        or kafka_missing
        or original_duplicates
        or kafka_duplicates
    ):
        raise ValueError(
            "Transaction ID validation failed."
        )

    # Merge records using transaction ID
    comparison_df = original.merge(
        streamed,
        on="_comparison_id",
        how="outer",
        suffixes=("_original", "_kafka"),
        indicator=True,
        validate="one_to_one"
    )

    matched_df = comparison_df[
        comparison_df["_merge"] == "both"
    ]

    matched_records = len(matched_df)

    missing_from_kafka = int(
        (comparison_df["_merge"] == "left_only").sum()
    )

    extra_in_kafka = int(
        (comparison_df["_merge"] == "right_only").sum()
    )

    # Compare important transaction fields
    fields_to_compare = [
        "amount",
        "currency",
        "payment_method",
        "transaction_status"
    ]

    field_results = []

    for column in fields_to_compare:

        left = matched_df[f"{column}_original"]
        right = matched_df[f"{column}_kafka"]

        if column == "amount":

            left_num = pd.to_numeric(
                left,
                errors="coerce"
            )

            right_num = pd.to_numeric(
                right,
                errors="coerce"
            )

            matches = np.isclose(
                left_num.to_numpy(
                    dtype=float,
                    na_value=np.nan
                ),
                right_num.to_numpy(
                    dtype=float,
                    na_value=np.nan
                ),
                equal_nan=True
            )

        else:

            left_text = (
                left.astype("string")
                .str.strip()
                .str.upper()
            )

            right_text = (
                right.astype("string")
                .str.strip()
                .str.upper()
            )

            same_values = (
                left_text.eq(right_text)
                .fillna(False)
            )

            both_missing = (
                left_text.isna()
                & right_text.isna()
            )

            matches = (
                same_values | both_missing
            ).to_numpy(dtype=bool)

        field_results.append({
            "column": column,
            "matching_records": int(matches.sum()),
            "mismatching_records": int((~matches).sum())
        })

    field_summary = pd.DataFrame(field_results)

    total_mismatches = int(
        field_summary["mismatching_records"].sum()
    )

    print("Original Transactions:", len(original))
    print("Kafka Transactions:", len(streamed))
    print("Matched Transaction IDs:", matched_records)
    print("Missing from Kafka:", missing_from_kafka)
    print("Extra in Kafka:", extra_in_kafka)

    print("\nDuplicate IDs in Original:", original_duplicates)
    print("Duplicate IDs in Kafka:", kafka_duplicates)

    print("\nFIELD-LEVEL COMPARISON")
    print(field_summary.to_string(index=False))

    return {
        "matched_records": matched_records,
        "missing_from_kafka": missing_from_kafka,
        "extra_in_kafka": extra_in_kafka,
        "original_duplicates": original_duplicates,
        "kafka_duplicates": kafka_duplicates,
        "original_missing_ids": original_missing,
        "kafka_missing_ids": kafka_missing,
        "total_field_mismatches": total_mismatches,
        "field_summary": field_summary
    }


# ============================================================
# 10. SAVE CSV AND JSON REPORTS
# ============================================================

def save_reports(
    stream_df,
    analytics_df,
    status_summary,
    payment_summary,
    currency_summary,
    risk_df,
    risk_summary,
    flagged_transactions,
    incomplete_records,
    comparison
):

    print("\n[8] SAVING CSV AND JSON REPORTS")
    print("-" * 55)

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    # Save received transactions
    stream_df.to_csv(
        OUTPUT_DIR / "kafka_received_transactions.csv",
        index=False
    )

    stream_df.to_json(
        OUTPUT_DIR / "kafka_received_transactions.json",
        orient="records",
        indent=2,
        date_format="iso"
    )

    # Save analytics summaries
    status_summary.to_csv(
        OUTPUT_DIR / "kafka_transaction_status_summary.csv",
        index=False
    )

    payment_summary.to_csv(
        OUTPUT_DIR / "kafka_payment_method_summary.csv",
        index=False
    )

    currency_summary.to_csv(
        OUTPUT_DIR / "kafka_currency_summary.csv",
        index=False
    )

    # Save risk monitoring reports
    risk_df.to_csv(
        OUTPUT_DIR / "kafka_risk_monitoring.csv",
        index=False
    )

    flagged_transactions.to_csv(
        OUTPUT_DIR / "kafka_flagged_transactions.csv",
        index=False
    )

    incomplete_records.to_csv(
        OUTPUT_DIR / "kafka_incomplete_risk_records.csv",
        index=False
    )

    risk_summary.to_csv(
        OUTPUT_DIR / "kafka_risk_summary.csv",
        index=False
    )

    # Save comparison report
    comparison["field_summary"].to_csv(
        OUTPUT_DIR / "kafka_data_comparison.csv",
        index=False
    )

    # Create streaming summary
    risk_counts = {
        level: int(
            (risk_df["risk_level"] == level).sum()
        )
        for level in [
            "High",
            "Review",
            "Normal",
            "Data Incomplete"
        ]
    }

    streaming_summary = {
        "run_id": RUN_ID,
        "kafka_topic": KAFKA_TOPIC,
        "total_transactions": len(stream_df),
        "risk_summary": risk_counts,
        "flagged_transactions": len(flagged_transactions),
        "incomplete_risk_records": len(incomplete_records),
        "matched_transaction_ids": comparison["matched_records"],
        "field_mismatches": comparison["total_field_mismatches"],
        "output_directory": str(OUTPUT_DIR)
    }

    with open(
        OUTPUT_DIR / "kafka_streaming_summary.json",
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            streaming_summary,
            file,
            indent=4
        )

    print("All Streaming Reports Saved Successfully!")

    return streaming_summary


# ============================================================
# 11. FINAL PROJECT VALIDATION
# ============================================================

def final_validation(
    original_df,
    producer_results,
    received_records,
    invalid_messages,
    processed_count,
    risk_df,
    flagged_transactions,
    incomplete_records,
    comparison
):

    print("\n[9] FINAL PROJECT VALIDATION")
    print("=" * 55)

    expected = len(original_df)

    required_files = [
        "kafka_received_transactions.csv",
        "kafka_received_transactions.json",
        "kafka_transaction_status_summary.csv",
        "kafka_payment_method_summary.csv",
        "kafka_currency_summary.csv",
        "kafka_risk_monitoring.csv",
        "kafka_flagged_transactions.csv",
        "kafka_incomplete_risk_records.csv",
        "kafka_risk_summary.csv",
        "kafka_data_comparison.csv",
        "kafka_streaming_summary.json"
    ]

    missing_files = [
        name
        for name in required_files
        if not (OUTPUT_DIR / name).is_file()
    ]

    risk_total = len(risk_df)

    validation_checks = {
        "Producer Delivered All Messages":
            producer_results["delivered"] == expected,

        "No Producer Delivery Failures":
            producer_results["failed"] == 0,

        "No Pending Producer Messages":
            producer_results["remaining"] == 0,

        "Consumer Processed All Messages":
            processed_count == expected,

        "Consumer Received All Valid Transactions":
            len(received_records) == expected,

        "No Invalid Consumer Messages":
            len(invalid_messages) == 0,

        "All Transaction IDs Matched":
            comparison["matched_records"] == expected
            and comparison["missing_from_kafka"] == 0
            and comparison["extra_in_kafka"] == 0,

        "No Duplicate Transaction IDs":
            comparison["original_duplicates"] == 0
            and comparison["kafka_duplicates"] == 0,

        "No Missing Transaction IDs":
            comparison["original_missing_ids"] == 0
            and comparison["kafka_missing_ids"] == 0,

        "All Compared Transaction Fields Match":
            comparison["total_field_mismatches"] == 0,

        "All Risk Records Classified":
            risk_total == expected
            and risk_df["risk_level"].notna().all(),

        "Incomplete Risk Records Identified":
            len(incomplete_records)
            == risk_df[RISK_COLUMNS].isna().any(axis=1).sum(),

        "All Required Output Files Available":
            len(missing_files) == 0

        
    }
    validation_checks = {
    check: bool(result)
    for check, result in validation_checks.items()
}

    project_status = (
        "PASSED"
        if all(validation_checks.values())
        else "REQUIRES ATTENTION"
    )

    final_report = {
        "project_name":
            "Payment Transaction Kafka Streaming and Analytics",

        "run_id": RUN_ID,
        "kafka_topic": KAFKA_TOPIC,
        "total_transactions": expected,

        "producer_delivered": producer_results["delivered"],
        "producer_failed": producer_results["failed"],
        "consumer_processed": processed_count,
        "consumer_valid": len(received_records),
        "consumer_invalid": len(invalid_messages),

        "matched_transaction_ids":
            comparison["matched_records"],

        "missing_from_kafka":
            comparison["missing_from_kafka"],

        "extra_in_kafka":
            comparison["extra_in_kafka"],

        "field_mismatches":
            comparison["total_field_mismatches"],

        "risk_summary": {
            level: int(
                (risk_df["risk_level"] == level).sum()
            )
            for level in [
                "High",
                "Review",
                "Normal",
                "Data Incomplete"
            ]
        },

        "flagged_transactions": len(flagged_transactions),
        "incomplete_risk_records": len(incomplete_records),

        "validation_checks": validation_checks,
        "missing_output_files": missing_files,
        "final_status": project_status
    }

    # Save final validation report
    report_path = (
        OUTPUT_DIR
        / "kafka_final_validation_report.json"
    )

    with open(
        report_path,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            final_report,
            file,
            indent=4
        )

    # Display final validation
    print("Total Transactions:", expected)
    print("Producer Delivered:", producer_results["delivered"])
    print("Consumer Received:", len(received_records))
    print("Invalid Messages:", len(invalid_messages))

    print("\nRISK MONITORING")

    for level, count in final_report["risk_summary"].items():
        print(f"{level}: {count}")

    print("\nVALIDATION CHECKLIST")

    for check, result in validation_checks.items():

        status = "PASS" if result else "FAIL"

        print(f"{check}: {status}")

    print("\nFINAL PROJECT STATUS:", project_status)
    print("Validation Report:", report_path)

    return final_report


# ============================================================
# 12. MAIN APPLICATION
# ============================================================

def main():

    print("=" * 65)
    print("PAYMENT TRANSACTION KAFKA STREAMING AND ANALYTICS")
    print("=" * 65)

    # Load dataset
    df = load_dataset()

    # Create Kafka topic
    create_kafka_topic()

    # Run Kafka Producer
    producer_results = publish_transactions(df)

    if (
        producer_results["delivered"] != len(df)
        or producer_results["failed"] != 0
        or producer_results["remaining"] != 0
    ):

        raise RuntimeError(
            "Kafka Producer delivery validation failed."
        )

    print("\nKafka Producer Completed Successfully!")

    # Run Kafka Consumer
    received_records, invalid_messages, processed_count = (
        consume_transactions(len(df))
    )

    if (
        len(received_records) != len(df)
        or len(invalid_messages) != 0
        or processed_count != len(df)
    ):

        raise RuntimeError(
            "Kafka Consumer validation failed."
        )

    stream_df = pd.DataFrame(received_records)

    # Generate payment analytics
    (
        analytics_df,
        status_summary,
        payment_summary,
        currency_summary
    ) = generate_analytics(stream_df)

    # Perform risk monitoring
    (
        risk_df,
        risk_summary,
        flagged_transactions,
        incomplete_records
    ) = monitor_risk(stream_df)

    # Compare original and Kafka datasets
    comparison = compare_datasets(
        df,
        stream_df
    )

    # Save all reports
    save_reports(
        stream_df,
        analytics_df,
        status_summary,
        payment_summary,
        currency_summary,
        risk_df,
        risk_summary,
        flagged_transactions,
        incomplete_records,
        comparison
    )

    # Perform final validation
    final_report = final_validation(
        df,
        producer_results,
        received_records,
        invalid_messages,
        processed_count,
        risk_df,
        flagged_transactions,
        incomplete_records,
        comparison
    )

    print("\n" + "=" * 65)

    if final_report["final_status"] == "PASSED":
        print("APPLICATION EXECUTED SUCCESSFULLY!")
    else:
        print("APPLICATION COMPLETED WITH VALIDATION ISSUES.")

    print("=" * 65)


# ============================================================
# APPLICATION ENTRY POINT
# ============================================================

if __name__ == "__main__":
    main()

#Startup & Execution Commands
#& "C:\kafka\kafka_2.13-4.4.0\bin\windows\kafka-server-start.bat" "C:\kafka\kafka_2.13-4.4.0\config\server-recovery.properties"

#Kafka Main Application – RUN
#.\.venv\Scripts\python.exe main.py
