1. Which payment methods have the highest transaction volumes?

**Finding:** UPI recorded the highest transaction volume with 388 transactions (42.17%), followed by Debit Card with 161 transactions (17.50%) and Credit Card with 101 transactions (10.98%).

**Business Insight:** UPI is the most frequently used payment method in the approved analytical dataset. The top three payment methods account for 70.65% of all 920 transaction records.

**Recommendation:** Monitor UPI transaction performance and maintain reliable payment processing services across all payment methods.

**Limitation:** Five records have missing payment method information. These records are included separately under the MISSING category.


 2. Which payment methods have the highest failure rates after accounting for transaction volume?

**Finding:** Wallet has the highest failure rate among identified payment methods at 14.81% (8 failed out of 54 eligible transactions), followed by IMPS at 14.29% (8 out of 56) and RTGS at 13.33% (2 out of 15).

UPI recorded 44 failed transactions, the highest absolute failure count, with a failure rate of 12.36% (44 out of 356 eligible transactions).

**Business Insight:** Wallet and IMPS show relatively higher failure rates. UPI contributes the highest number of failed transactions because of its higher transaction volume.

**Recommendation:** Management should investigate Wallet and IMPS failure patterns and monitor UPI failures closely to improve overall payment performance.

**Data Limitation:** Failure rates are calculated using only SUCCESS and FAILED transactions. Pending, reversed, and timeout transactions are excluded. The MISSING payment method category has a 20% failure rate based on only 5 records, so it is not a reliable basis for comparison.

**Eligible Population:** 840 transactions (743 successful + 97 failed).


 3. Which gateways require further performance investigation?

**Finding:** GATEWAY-D has the highest failure rate among identified gateways at 17.65% (24 failed out of 136 eligible transactions), followed by GATEWAY-E at 16.67% (15 failed out of 90 eligible transactions).

Other gateway failure rates:
- GATEWAY-A: 10.00%
- GATEWAY-B: 8.50%
- GATEWAY-C: 8.88%

**Business Insight:** GATEWAY-D and GATEWAY-E have higher failure rates than the overall eligible transaction failure rate of 11.55%. GATEWAY-B has the lowest failure rate at 8.50%.

**Recommendation:** Management should investigate GATEWAY-D and GATEWAY-E to identify possible technical issues, network problems, or gateway-specific processing failures. Gateway performance should be monitored regularly.

**Data Limitation:** Five transactions have missing gateway information, including two failed transactions. Their failure rate is 40%, but this small sample cannot represent an actual gateway's performance.

**Eligible Population:** 840 transactions (743 successful + 97 failed).



 4. Which channels show unusual transaction patterns?

**Finding:** QR recorded the highest failure rate among channels at 16.49% (16 failed out of 97 eligible transactions), followed by POS at 12.60% (16 out of 127) and API at 12.22% (11 out of 90).

Mobile App recorded the highest absolute number of failed transactions with 38 failures. Web showed the highest timeout rate at 2.52% (4 out of 159 total transactions).

**Business Insight:** QR shows the highest observed failure percentage, while Mobile App contributes the largest number of failed transactions because of its higher transaction volume. Web also shows a comparatively higher timeout rate.

**Recommendation:** Management should investigate QR failure patterns, monitor Mobile App failures, and review timeout occurrences in the Web channel.

**Data Limitation:** Failure rates include only SUCCESS and FAILED transactions. Pending, reversed, and timeout transactions are excluded from the failure-rate denominator. These are observed patterns in synthetic training data and do not establish the causes of transaction failures.

**Eligible Population:** 840 transactions (743 successful + 97 failed).



 5. Are high transaction amounts associated with any other observed risk indicators?

**Finding:** A total of 92 high-amount transactions were identified from 911 valid transaction amount records using currency-wise 90th percentile thresholds (10.10%).

The analysis compared high-amount transactions with other transactions using four risk indicators:

- Low Device Trust: 28 out of 91 valid high-amount records (30.77%), compared with 199 out of 812 other records (24.51%).
- High Merchant Risk (score >= 70): 23 out of 92 high-amount records (25.00%), compared with 237 out of 819 other records (28.94%).
- High Transaction Frequency (5 or more previous 24-hour transactions): 16 out of 92 high-amount records (17.39%), compared with 118 out of 819 other records (14.41%).
- Chargeback History: 16 out of 92 high-amount records (17.39%), compared with 191 out of 819 other records (23.32%).

**Business Insight:** High-amount transactions show a slightly higher proportion of low device trust and high transaction frequency. However, high merchant risk and chargeback history are less common in the high-amount group. Therefore, no consistent association between high transaction amounts and all risk indicators was observed.

**Recommendation:** Review high-amount transactions alongside device trust scores, merchant risk scores, previous transaction frequency, and chargeback history. Prioritize records containing multiple risk indicators for further investigation.

**Data Limitation:** High-amount transactions were identified using currency-specific 90th percentile thresholds because different currencies cannot be directly compared without reliable conversion rates. Some currency groups have small sample sizes. These observations do not establish causation or confirm fraudulent activity.


# 6. Are high merchant risk scores associated with higher failure rates in this dataset?

**Finding:** Merchant risk scores were divided into two groups using the 75th percentile threshold of 74.05.

- High Risk (score >= 74.05): 19 failed transactions out of 199 eligible transactions, resulting in a 9.55% failure rate.
- Other Risk (score < 74.05): 78 failed transactions out of 641 eligible transactions, resulting in a 12.17% failure rate.

**Business Insight:** High-risk merchant transactions showed a lower failure rate than other merchant transactions in this dataset. Therefore, higher merchant risk scores were not associated with higher transaction failure rates in this analysis.

**Recommendation:** Management should review merchant risk scores alongside transaction outcomes, device trust scores, transaction frequency, and chargeback history before making risk-related decisions.

**Data Limitation:** The 75th percentile threshold of 74.05 is an analytical choice based on the cleaned dataset. The analysis includes only SUCCESS and FAILED transactions. The observed relationship does not establish causation or confirm fraud.

**Eligible Population:** 840 transactions (743 successful + 97 failed).


# 7. What proportion of the data required cleaning or quarantine?

**Finding:** Out of 1,000 original transaction records, 141 records (14.1%) were flagged under the selected data quality checks. During preprocessing, 80 records (8.0%) were quarantined, while 920 records (92.0%) were retained in the approved cleaned dataset.

**Business Insight:** Missing values, duplicate transaction IDs, inconsistent transaction statuses, and invalid numeric values were among the identified data quality concerns. The quarantine process helped separate records that could not be reliably corrected from the approved analytical dataset.

**Recommendation:** Prioritize missing-value investigation, duplicate transaction ID resolution, and transaction status validation. Maintain quarantine records with documented reasons and source identifiers.

**Data Limitation:** The 14.1% represents the selected-rule review rate, while 8.0% represents the actual quarantine rate. These are separate measurements and should not be added. Not every flagged record required quarantine because some issues could be handled through preprocessing.


# 8. Which data quality problems create the greatest risk for reporting?

**Finding:** The initial data quality assessment identified several important issues:

- 15 duplicated transaction IDs affecting 30 records in repeated-ID groups.
- 8 exact duplicate rows.
- 26 status and failure-reason inconsistencies.
- 15 missing or invalid transaction timestamps, including 8 missing and 7 invalid values.
- 13 missing or invalid transaction amounts.
- 9 non-positive transaction amounts requiring investigation.
- 5 negative transaction fees.
- 5 invalid device trust scores.
- 5 invalid merchant risk scores.

**Business Insight:** Duplicate transaction IDs can affect transaction counts and reporting accuracy. Missing or invalid timestamps can affect daily transaction trends. Missing transaction amounts can impact transaction value calculations. Status and failure-reason inconsistencies can affect failure analysis and operational reporting.

**Recommendation:** Prioritize duplicate transaction ID investigation, timestamp validation, transaction amount completeness, and transaction status consistency. Maintain automated data quality checks.

**Data Limitation:** Some records contain multiple data quality issues. Missing failure reasons are not automatically errors because their validity depends on transaction status.


# 9. Which metrics should management monitor regularly?

**Finding:** The approved cleaned dataset contains 920 transaction records with the following performance indicators:

- Successful transactions: 743.
- Failed transactions: 97.
- Pending transactions: 36.
- Reversed transactions: 27.
- Timeout transactions: 17.
- Success rate: 88.45%.
- Failure rate: 11.55%.
- Unique transaction IDs: 920.
- Unique customers: 577.
- Unique merchants: 159.
- Average transactions per customer: 1.59.
- International transaction percentage: 13.04%.
- High-risk merchant transaction share: 28.59% (merchant risk score >= 70).

Gateway-D recorded a 17.65% failure rate, Gateway-E recorded 16.67%, and QR recorded a 16.49% failure rate.

**Business Insight:** Transaction success rate, failure rate, payment method performance, gateway performance, channel performance, transaction values, and data quality are important indicators of payment business performance.

**Recommendation:** Management should regularly monitor the following KPIs:

1. Total transaction volume and unique transaction IDs.
2. Transaction success rate and failure rate.
3. Pending, reversed, and timeout transaction counts.
4. Payment method, gateway, and channel failure rates.
5. Average and median transaction amounts by currency.
6. Total and average transaction fees by currency.
7. International transaction percentage.
8. Average transactions per customer.
9. High-risk merchant transaction share.
10. Data quality issue rate and quarantine rate.

**Data Limitation:** These findings are based on synthetic training data. Operational targets and long-term performance trends require additional historical production data. Success and failure rates use only SUCCESS and FAILED transactions as the eligible population. Transaction amounts and fees must be reported separately by currency without reliable exchange-rate conversion.


# 10. What additional data would be required for a reliable fraud-risk model?

**Finding:** The current dataset contains some risk indicators, including device trust score, merchant risk score, transaction frequency, and chargeback history. However, it does not contain sufficient confirmed fraud outcomes and detailed historical information.

The following additional data would improve fraud-risk analysis:

1. Confirmed fraud labels and investigation outcomes.
2. Authentication and OTP verification details.
3. Device identification and device history.
4. IP reputation and network information.
5. Detailed customer transaction history.
6. Merchant verification and business information.
7. Confirmed chargeback and dispute outcomes.
8. Payment gateway response codes and processing details.

**Business Insight:** The existing dataset helps identify unusual transaction patterns, but it is insufficient for developing and validating a reliable fraud-risk prediction model.

**Recommendation:** Collect verified fraud outcomes, authentication records, device information, IP reputation, customer and merchant histories, and detailed chargeback information before developing a fraud-risk model.

**Data Limitation:** Without confirmed fraud labels and sufficient historical records, a reliable supervised fraud-risk model cannot be developed or properly evaluated. High transaction amounts or risk scores alone cannot confirm fraudulent activity.


## Five Business Recommendations

### 1. Improve UPI Payment Monitoring

UPI recorded the highest transaction volume with 388 transactions (42.17%) and 44 failed transactions among 356 eligible transactions.

Management should continuously monitor UPI payment performance and investigate recurring failure patterns.

### 2. Investigate Gateway Performance

Gateway-D recorded a 17.65% failure rate, followed by Gateway-E at 16.67%.

Management should investigate gateway-specific processing issues and monitor gateway performance regularly.

### 3. Improve Channel Performance

QR recorded the highest channel failure rate at 16.49%, while Mobile App recorded the highest failed transaction count with 38 failures.

Management should investigate QR failure patterns and monitor Mobile App transaction performance.

### 4. Strengthen Data Quality Controls

Out of 1,000 original records, 141 records (14.1%) were flagged under selected data quality checks. A total of 80 records (8.0%) were quarantined during preprocessing.

Management should improve duplicate detection, missing-value handling, timestamp validation, and transaction status consistency.

### 5. Improve Merchant and Transaction Risk Monitoring

The cleaned dataset showed that 28.59% of transactions involved merchants with risk scores of 70 or higher.

Management should review high-risk merchant transactions alongside device trust scores, transaction frequency, chargeback history, and other risk indicators.

These records should be investigated using multiple indicators rather than automatically classified as fraudulent.


## Project Limitations

- The dataset contains synthetic training data rather than actual production payment records.
- The original dataset contains only 1,000 transaction records.
- Confirmed fraud labels are unavailable.
- Some transaction fields contain missing or inconsistent values.
- Some records required quarantine during preprocessing.
- Some currency groups contain relatively few records.
- Failure rate calculations include only SUCCESS and FAILED transactions.
- Different currency amounts cannot be directly compared without reliable exchange rates.
- The analysis identifies unusual patterns but does not establish fraud or causation.
- Historical production data is required to evaluate long-term payment performance.


## Additional Data Requirements

A more reliable payment analytics and fraud-risk solution would benefit from:

1. Confirmed fraud labels and investigation results.
2. Authentication and OTP verification records.
3. Device fingerprint and historical device activity.
4. IP address reputation and geolocation information.
5. Detailed customer transaction history.
6. Merchant verification and transaction history.
7. Confirmed chargeback and dispute records.
8. Gateway response codes, processing latency, and failure details.