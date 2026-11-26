# Payment Transaction Data Quality and Analytics

## Phase 5 & Phase 6 — EDA and KPI Report

### Phase 5: Exploratory Data Analysis

| Analysis | Finding |
|---|---|
| Total Transaction Records | 1,000 |
| Unique Transaction IDs | 985 |
| Successful Transactions | 805 |
| Failed Transactions | 111 |
| Pending Transactions | 38 |
| Reversed Transactions | 28 |
| Timeout Transactions | 18 |
| Transactions with Customer ID | 993 |
| Unique Customers | 604 |
| Average Transactions per Customer | 1.64 |
| Domestic Transactions | 871 |
| International Transactions | 129 |
| Missing City Values | 8 |
| Missing Country Values | 0 |
| Unique Cities | 12 |
| Unique Countries | 5 |
| Country-Flag Mismatches | 217 |

### Phase 6: KPI Calculation

| KPI | Finding |
|---|---|
| Total Transaction Count | 1,000 |
| Unique Transaction ID Count | 985 |
| Successful Transaction Count | 805 |
| Failed Transaction Count | 111 |
| Pending Transaction Count | 38 |
| Reversed Transaction Count | 28 |
| Timeout Transaction Count | 18 |
| Success Rate | 87.88% |
| Failure Rate | 12.12% |
| Average Transactions per Customer | 1.64 |
| International Transaction Percentage | 12.90% |
| High-Risk Merchant Transaction Share | 28.30% |
| Data Quality Issue Rate | 30.30% |

### Currency-Wise Transaction Amounts and Fees

| Currency | Average Amount | Median Amount | Total Fees | Average Fee |
|---|---:|---:|---:|---:|
| AED | 2451.05 | 539.27 | 186.76 | 8.89 |
| EUR | 2904.42 | 1026.66 | 372.04 | 11.63 |
| GBP | 1439.83 | 817.74 | 87.39 | 4.60 |
| INR | 2287.23 | 1180.64 | 9062.79 | 10.21 |
| USD | 1727.97 | 1003.55 | 349.06 | 8.73 |

### Failure Rate Analysis

| Category | Finding |
|---|---|
| Payment Method | IMPS had the highest failure rate among named methods at 14.75%. |
| Payment Method | WALLET failure rate was 14.04%. |
| Payment Method | UPI failure rate was 13.04%, with 51 failed transactions. |
| Gateway | Gateway-D had the highest observed failure rate among named gateways at 18.12%. |
| Gateway | Gateway-E failure rate was 17.35%. |
| Channel | QR had the highest observed failure rate at 15.84%. |
| Channel | Web had the lowest observed failure rate at 9.09%. |

### Data Quality and Analysis Limitations

| Issue | Finding |
|---|---|
| Duplicate Transaction IDs | 15 repeated IDs were identified. |
| Country and International Flag | 217 potential mismatches were identified using the India-domestic assumption. |
| High-Risk Merchant | Risk score >= 70 was used as an analysis threshold. |
| Different Currencies | Amounts and fees were reported separately by currency. |
| KPI Denominator | Success and failure rates use only SUCCESS and FAILED transactions. |
| Data Quality Issue Rate | 303 records had at least one issue under the defined checks. |

### Conclusion

The analysis summarizes transaction performance, customer activity, payment-method and gateway failure rates, geographic patterns, currency-wise transaction values, and data quality issues.

Gateway-D, Gateway-E, QR, IMPS, and WALLET showed higher observed failure rates in their respective comparisons and may require further investigation. These observations do not establish causation or fraud.

The dataset is synthetic training data. All assumptions and unresolved data-quality issues should be reviewed before final submission.
