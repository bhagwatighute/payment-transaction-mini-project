# Payment Transaction Data Quality and Analytics

## 1. Project Overview

This project focuses on performing end-to-end data quality assessment and analytics on payment transaction data using Python.

The project uses a synthetic payment transaction dataset containing 1,000 original records and 25 columns.

The objective is to transform raw payment transaction data into a reliable, cleaned, validated, and business-ready analytical dataset.

After preprocessing:

- Original Raw Records: 1,000
- Approved Cleaned Records: 920
- Quarantined Records: 80
- Dataset Columns: 25

## 2. Project Objectives

- Understand and inspect raw payment transaction data.
- Identify missing values and duplicate records.
- Assess data quality and validate business rules.
- Clean and standardize transaction data.
- Investigate invalid and inconsistent records.
- Preserve unresolved records in a quarantine dataset.
- Perform Exploratory Data Analysis (EDA).
- Calculate important business KPIs.
- Investigate outliers and unusual transaction patterns.
- Create meaningful data visualizations.
- Generate evidence-based business insights.
- Provide actionable business recommendations.

## 3. Business Scenario

A digital payment processing company wants to understand its payment transaction performance, transaction failures, customer behavior, merchant risk, gateway performance, and data quality issues.

The raw dataset may contain missing values, duplicate transaction IDs, inconsistent categories, invalid dates, unusual transaction amounts, and other data quality problems.

As a Data Analyst, the responsibility is to assess data quality, preprocess and validate the dataset, perform analysis, calculate KPIs, and communicate meaningful insights to management.

**Important:** The dataset is synthetic training data and does not represent actual production financial transactions.

## 4. Dataset Information

**Dataset:** `industry_payment_transactions_1000.csv`

**Original Records:** 1,000

**Columns:** 25

The dataset contains the following columns:

1. transaction_id
2. customer_id
3. merchant_id
4. transaction_timestamp
5. amount
6. currency
7. payment_method
8. transaction_status
9. transaction_type
10. channel
11. merchant_category
12. city
13. country
14. gateway
15. device_type
16. failure_reason
17. is_international
18. ip_address
19. customer_age
20. account_age_days
21. transaction_fee
22. device_trust_score
23. previous_24h_txn_count
24. chargeback_history_count
25. merchant_risk_score

## 5. Technologies and Tools

- Python 3.12
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Plotly
- Jupyter Notebook
- Visual Studio Code
- Git and GitHub

## 6. Project Folder Structure

```text
payment-transaction-mini-project/
│
├── data/
│   ├── raw/
│   │   └── industry_payment_transactions_1000.csv
│   │
│   ├── processed/
│   │   ├── processed_transactions.csv
│   │   └── cleaned_transactions.csv
│   │
│   └── quarantine/
│       ├── quarantined_records.csv
│       └── quarantined_transactions.csv
│
├── notebooks/
│   ├── phase_01_data_understanding.ipynb
│   ├── phase_02_data_quality_assessment.ipynb
│   ├── phase_03_data_preprocessing.ipynb
│   ├── phase_04_data_validation.ipynb
│   ├── phase_05_06_09_eda_kpis_insights_documentation_corrected.ipynb
│   ├── phase_07_outlier_analysis_FINAL.ipynb
│   └── phase_08_visualization.ipynb
│
├── src/
│   ├── profiling.py
│   ├── cleaning.py
│   ├── validation.py
│   ├── kpi_calculations.py
│   └── reporting.py
│
├── reports/
│   ├── data_dictionary.csv
│   ├── phase_01_data_dictionary.csv
│   ├── data_quality_report.csv
│   ├── cleaning_log.csv
│   ├── kpi_summary.csv
│   ├── anomaly_report.csv
│   ├── business_insights.md
│   │
│   ├── phase_02_data_quality_report.csv
│   ├── phase_03_data_quality_report.csv
│   ├── phase_04_validation_report.csv
│   ├── phase_04_unresolved_issues_review.csv
│   ├── phase_06_kpi_definitions_assumptions.csv
│   ├── phase_07_anomaly_investigation.csv
│   ├── phase_07_duplicate_review.csv
│   │
│   ├── chart_01_phase_08_transaction_count_by_status.png
│   ├── chart_02_phase_08_daily_transaction_volume.png
│   ├── chart_03_phase_08_transaction_count_by_payment_method.png
│   ├── chart_04_phase_08_failure_rate_by_payment_method.png
│   ├── chart_05_phase_08_transaction_volume_by_channel.png
│   ├── chart_06_phase_08_gateway_performance_comparison.png
│   ├── chart_07_phase_08_transaction_amount_distribution.html
│   └── chart_08_phase_08_merchant_risk_score_distribution.html
│
├── tests/
│   ├── __init__.py
│   └── test_data_quality.py
│
└── README.md
```

## 7. Project Phases

| Phase | Description |
|---|---|
| Phase 1 | Data Understanding |
| Phase 2 | Data Quality Assessment |
| Phase 3 | Data Preprocessing |
| Phase 4 | Data Validation and Business Rules |
| Phase 5 | Exploratory Data Analysis (EDA) |
| Phase 6 | KPI Calculation |
| Phase 7 | Outlier and Anomaly Investigation |
| Phase 8 | Data Visualization |
| Phase 9 | Business Insights and Recommendations |
| Phase 10 | Final Project Output |
| Phase 11 | Final Presentation |

## 8. Data Preprocessing and Validation

The preprocessing and validation activities include:

- Standardizing column names and text values.
- Handling missing values.
- Converting timestamps into datetime format.
- Converting numeric columns into suitable data types.
- Investigating duplicate transaction IDs.
- Validating payment methods, currencies, and transaction statuses.
- Checking transaction amounts and transaction fees.
- Validating customer age and account age.
- Checking device trust and merchant risk score ranges.
- Validating IP address formats.
- Investigating country and international flag consistency.
- Quarantining unresolved records with documented reasons.
- Preserving the original raw dataset.

The approved cleaned analytical dataset contains 920 records, while 80 unresolved records are maintained separately in quarantine.

## 9. Exploratory Data Analysis

The project includes the following analytical areas:

- Transaction overview and date coverage.
- Payment method analysis.
- Customer transaction behavior.
- Merchant performance and risk analysis.
- Gateway performance analysis.
- Channel-wise transaction analysis.
- Geographic transaction analysis.
- Transaction amount distribution.

## 10. KPI Calculations

The following business KPIs are included:

1. Total transaction count.
2. Unique transaction ID count.
3. Successful transaction count.
4. Failed transaction count.
5. Pending transaction count.
6. Reversed transaction count.
7. Timeout transaction count.
8. Success rate.
9. Failure rate.
10. Average transaction amount.
11. Median transaction amount.
12. Total transaction fees.
13. Average transaction fee.
14. International transaction percentage.
15. Transactions per customer.
16. Failure rate by payment method.
17. Failure rate by gateway.
18. Failure rate by channel.
19. High-risk merchant transaction share.
20. Data quality issue rate.

**KPI Calculation Considerations:**

- Success and failure rates use eligible SUCCESS and FAILED transactions.
- Pending, reversed, and timeout transactions are excluded from the success and failure rate denominator.
- Transaction amounts and fees are analyzed separately by currency.
- Different currency values are not combined without a reliable conversion method.
- The eligible population and denominator are documented for relevant KPIs.

## 11. Outlier and Anomaly Investigation

The project investigates:

- Transaction amount percentiles.
- Potential transaction amount outliers using the IQR method.
- Unusually high transaction amounts.
- Repeated transactions with identical or similar values.
- Unusually high transaction frequency.
- Low device trust scores.
- High merchant risk scores.
- Combinations of transaction risk indicators.
- Anomaly patterns across payment methods and gateways.

Outliers are flagged for investigation and are not automatically classified as fraudulent transactions.

## 12. Data Visualization

Eight mandatory charts are developed using Matplotlib, Seaborn, and Plotly.

| No. | Chart | Library |
|---|---|---|
| 1 | Transaction Count by Status | Matplotlib |
| 2 | Daily Transaction Volume | Matplotlib |
| 3 | Transaction Count by Payment Method | Matplotlib |
| 4 | Failure Rate by Payment Method | Matplotlib |
| 5 | Transaction Volume by Channel | Matplotlib |
| 6 | Gateway Performance Comparison | Seaborn |
| 7 | Transaction Amount Distribution | Plotly |
| 8 | Merchant Risk Score Distribution | Plotly |

All charts include suitable titles, axis labels, and business interpretations.

Plotly charts are saved as interactive HTML files, while Matplotlib and Seaborn charts are saved as PNG files.

## 13. Business Insights and Recommendations

The business insights report addresses the following questions:

1. Which payment methods have the highest transaction volumes?
2. Which payment methods have the highest failure rates after accounting for transaction volume?
3. Which gateways require further performance investigation?
4. Which channels show unusual transaction patterns?
5. Are high transaction amounts associated with other observed risk indicators?
6. Are high merchant risk scores associated with higher failure rates?
7. What proportion of the data required cleaning or quarantine?
8. Which data quality problems create the greatest risk for reporting?
9. Which metrics should management monitor regularly?
10. What additional data would be required for a reliable fraud-risk model?

The report also includes five evidence-based business recommendations, project limitations, and additional data requirements.

**Report Location:** `reports/business_insights.md`

## 14. Python Modules

The `src/` directory contains reusable Python modules.

| Module | Purpose |
|---|---|
| profiling.py | Generates data profiling summaries |
| cleaning.py | Handles data cleaning and standardization |
| validation.py | Performs data validation checks |
| kpi_calculations.py | Calculates business KPIs |
| reporting.py | Generates and exports analytical reports |

## 15. Automated Data Quality Testing

Automated tests are available in:

`tests/test_data_quality.py`

The tests cover:

- Row preservation during cleaning.
- Timestamp conversion.
- Validation report generation.
- Duplicate transaction ID checks.

### Run Automated Tests

Execute the following command from the project root:

```bash
python -m unittest discover -s tests -p "test_data_quality.py" -v
```

The project test suite contains four automated data quality test cases.

## 16. Installation and Setup

### Step 1: Clone the Repository

```bash
git clone <your-github-repository-url>
```

### Step 2: Navigate to the Project Directory

```bash
cd payment-transaction-mini-project
```

### Step 3: Create a Virtual Environment

```bash
python -m venv .venv
```

### Step 4: Activate the Virtual Environment

For Windows PowerShell:

```bash
.venv\Scripts\Activate.ps1
```

### Step 5: Install Required Libraries

```bash
pip install pandas numpy matplotlib seaborn plotly jupyter
```

### Step 6: Launch Jupyter Notebook

```bash
jupyter notebook
```

Open the required project notebooks from the `notebooks/` directory.

## 17. Key Analytical Considerations

- The original raw dataset is preserved without modification.
- All preprocessing decisions and assumptions are documented.
- Missing values, duplicates, anomalies, and legitimate business exceptions are treated separately.
- Unresolved records are preserved in the quarantine dataset.
- KPI calculations use documented eligible populations and denominators.
- Currency differences are handled correctly.
- High-risk scores and outliers are not automatically considered fraud.
- Small sample sizes are considered when interpreting results.
- The dataset is synthetic and has limitations for real-world operational conclusions.

## 18. Project Status

The project covers the complete Data Analyst workflow:

- Data Understanding
- Data Quality Assessment
- Data Preprocessing
- Data Validation
- Exploratory Data Analysis
- KPI Calculation
- Outlier and Anomaly Investigation
- Data Visualization
- Business Insights and Recommendations

The final project output includes notebooks, processed datasets, reports, visualizations, reusable Python modules, and automated data quality tests.

## 19. Conclusion

This project demonstrates an end-to-end Data Analyst workflow for payment transaction data.

It converts raw transaction data into a cleaned and validated analytical dataset, calculates business KPIs, investigates unusual transaction patterns, creates meaningful visualizations, and provides evidence-based business recommendations.

The project provides practical experience in Python, Pandas, NumPy, Matplotlib, Seaborn, Plotly, data cleaning, data validation, exploratory data analysis, KPI calculations, and business reporting.

**Final Objective:** Demonstrate the ability to transform raw payment transaction data into reliable, validated, and business-ready insights.