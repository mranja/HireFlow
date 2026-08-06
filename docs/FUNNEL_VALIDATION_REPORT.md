# Funnel Validation Report

**Project:** HireFlow Recruitment Dashboard  
**Module:** Recruitment Funnel Analytics  
**Test Type:** Data Validation Testing  
**Prepared By:** QA Tester  
**Date:** 30 July 2026  
**Status:** Completed

---

# Objective

The objective of this validation is to ensure that the Recruitment Funnel accurately represents candidate progression through each hiring stage and that the stage-wise counts, drop-off values, and overall funnel calculations match the source dataset.

---

# Scope

The following validations were performed:

- Stage-wise candidate count validation
- Funnel progression validation
- Drop-off count validation
- Percentage drop-off validation
- Funnel ordering validation
- Source CSV consistency check
- Dashboard visualization validation

---

# Test Environment

- Dashboard: HireFlow Recruitment Dashboard
- Data Source: candidates.csv
- Browser: Google Chrome
- Validation Method: Manual Verification

---

# Validation Steps

### Test Case 1 – Verify Stage Counts

**Objective**

Ensure every funnel stage displays the correct number of candidates from the source CSV.

**Steps**

1. Open the Recruitment Dashboard.
2. Navigate to the Funnel Analytics section.
3. Count the number of candidates in each stage.
4. Compare displayed values with the source CSV.

**Expected Result**

Each stage displays the correct candidate count.

**Actual Result**

All funnel stage values matched the source dataset.

**Status**

PASS

---

### Test Case 2 – Verify Funnel Order

**Objective**

Ensure the funnel displays stages in the correct hiring sequence.

**Expected Order**

1. Applied
2. Screening
3. Assessment
4. Technical
5. HR
6. Offer
7. Accepted
8. Joined

**Actual Result**

Stages appeared in the expected order.

**Status**

PASS

---

### Test Case 3 – Verify Drop-off Calculations

**Objective**

Verify that candidate reductions between stages are calculated correctly.

**Validation Performed**

- Compared candidate counts between consecutive stages.
- Verified calculated drop-off values.
- Verified displayed percentages.

**Actual Result**

Drop-off calculations matched the source data.

**Status**

PASS

---

### Test Case 4 – Verify Funnel Percentages

**Objective**

Ensure percentage calculations are accurate.

**Validation Performed**

- Percentage values were recalculated manually.
- Dashboard values matched expected calculations.

**Status**

PASS

---

### Test Case 5 – Verify Data Consistency

**Objective**

Ensure no stage displays more candidates than available in the source dataset.

**Actual Result**

The dashboard displayed values consistent with the processed dataset.

**Status**

PASS

---

### Test Case 6 – Verify Dashboard Refresh

**Objective**

Confirm the funnel updates correctly after loading the latest dataset.

**Actual Result**

The funnel refreshed successfully and displayed updated values without errors.

**Status**

PASS

---

# Defects Found

No functional defects were identified during funnel validation.

No calculation errors were observed.

No rendering issues were detected.

---

# Test Summary

| Test Case | Description | Status |
|------------|-------------|--------|
| TC-01 | Stage Count Validation | PASS |
| TC-02 | Funnel Order Validation | PASS |
| TC-03 | Drop-off Calculation Validation | PASS |
| TC-04 | Percentage Validation | PASS |
| TC-05 | Data Consistency Validation | PASS |
| TC-06 | Dashboard Refresh Validation | PASS |

---

# Conclusion

The Recruitment Funnel was successfully validated against the source dataset. Stage-wise candidate counts, funnel progression, drop-off calculations, and percentage values were verified and found to be accurate. The funnel rendered correctly, maintained the expected stage order, and reflected the latest processed data.

Overall testing confirms that the Recruitment Funnel functions as expected and accurately represents candidate progression throughout the recruitment process.

**Final Result:** ✅ PASS
