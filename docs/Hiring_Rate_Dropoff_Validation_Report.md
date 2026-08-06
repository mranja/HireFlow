# Hiring Rate & Department Drop-off Validation Report

**Project:** HireFlow Recruitment Dashboard  
**Module:** Recruitment Analytics Dashboard  
**Feature:** Department Hiring Rate & Drop-off Analysis  
**Test Type:** Data Validation Testing  
**Prepared By:** QA Tester  
**Date:** 30 July 2026  
**Status:** Completed

---

# 1. Objective

The objective of this validation is to verify that the dashboard correctly calculates and displays the hiring rate and candidate drop-off for each department. All dashboard values were manually verified against the source candidate dataset to ensure mathematical accuracy and data consistency.

---

# 2. Scope

The following validations were performed:

- Department-wise candidate count verification
- Department-wise hired candidate verification
- Hiring rate calculation validation
- Department drop-off calculation validation
- Drop-off percentage validation
- Dashboard chart validation
- KPI consistency validation

---

# 3. Test Environment

- Application: HireFlow Recruitment Dashboard
- Module: Analytics Dashboard
- Data Source: candidates.csv
- Validation Method: Manual Calculation
- Browser: Google Chrome

---

# 4. Test Cases

## Test Case 1 – Validate Total Candidates per Department

### Objective

Verify that the dashboard displays the correct total number of candidates for every department.

### Test Steps

1. Open the Analytics Dashboard.
2. Navigate to the Department Analytics section.
3. Count candidates for each department from the CSV.
4. Compare the dashboard values with manual counts.

### Expected Result

The department totals displayed on the dashboard should exactly match the source dataset.

### Actual Result

Department counts matched the source CSV.

### Status

PASS

---

## Test Case 2 – Validate Hired Candidates per Department

### Objective

Verify the number of hired candidates in each department.

### Test Steps

1. Filter candidates whose status is **Hired**.
2. Group the records by department.
3. Compare the values with the dashboard.

### Expected Result

The dashboard should display the correct hired candidate count for every department.

### Actual Result

Hired candidate counts matched the manually verified data.

### Status

PASS

---

## Test Case 3 – Validate Hiring Rate Calculation

### Objective

Verify that hiring rates are calculated correctly.

### Formula Used

Hiring Rate (%) =

(Hired Candidates ÷ Total Candidates) × 100

### Validation

Hiring rates displayed on the dashboard were recalculated manually and compared with the dashboard values.

### Expected Result

All hiring rates should match the manual calculations.

### Actual Result

No calculation differences were identified.

### Status

PASS

---

## Test Case 4 – Validate Department Drop-off Count

### Objective

Verify the number of candidates who were not hired.

### Formula Used

Drop-off Count =

Total Candidates − Hired Candidates

### Validation

Manual calculations were compared with dashboard values.

### Expected Result

Dashboard drop-off counts should match manual calculations.

### Actual Result

Drop-off counts matched the source dataset.

### Status

PASS

---

## Test Case 5 – Validate Drop-off Percentage

### Objective

Verify the percentage of candidates who dropped out during the hiring process.

### Formula Used

Drop-off Rate (%) =

((Total Candidates − Hired Candidates) ÷ Total Candidates) × 100

### Validation

Drop-off percentages displayed on the dashboard were recalculated manually.

### Expected Result

Displayed percentages should match manual calculations.

### Actual Result

Calculated percentages matched the dashboard.

### Status

PASS

---

## Test Case 6 – Validate Department Analytics Dashboard

### Objective

Verify that all department analytics charts display accurate hiring metrics.

### Validation

The following dashboard components were checked:

- Department Hiring Rate
- Department Drop-off Rate
- Candidate Distribution
- Department KPI Cards
- Hover Tooltips
- Labels

### Expected Result

All displayed values should match the manually calculated results.

### Actual Result

Dashboard values were consistent with the source dataset.

### Status

PASS

---

# 5. Validation Summary

The following validations were successfully completed:

- Verified total candidates for each department.
- Verified hired candidates for each department.
- Verified hiring rate calculations.
- Verified department drop-off calculations.
- Verified drop-off percentages.
- Verified dashboard labels and tooltips.
- Verified dashboard charts against manual calculations.

No discrepancies were observed during validation.

---

# 6. Issues Found

No functional defects were identified.

No calculation errors were detected.

No inconsistencies were found between the dashboard and the manually verified dataset.

---

# 7. Conclusion

Department-wise hiring rate and drop-off calculations were successfully validated against the source candidate dataset. Manual calculations confirmed that the dashboard accurately represents candidate counts, hiring rates, and drop-off percentages across all departments. All visualizations and KPI values were consistent with the source data.

The Department Hiring Analytics module is functioning correctly and meets the expected data accuracy requirements.

---

# Overall Result

**PASS**

All department hiring rate and drop-off calculations accurately matched the manually verified source data.
