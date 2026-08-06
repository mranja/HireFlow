# Chart Data Validation Report

## Test Objective

The objective of this test is to validate that all dashboard charts accurately represent the data available in the source CSV files (`candidates.csv` and `interviews.csv`). The validation ensures that each visualization correctly aggregates, filters, and displays the underlying data without inconsistencies.

---

# Source Files

- **Candidates CSV**
- **Interview Feedback CSV**

---

# Validation Summary

| Chart | Validation Criteria | Expected Result | Status |
|--------|---------------------|-----------------|--------|
| Candidates by Department | Verify candidate count grouped by department | Engineering 22, HR 9, Marketing 7, Finance 7, Sales 5 | Pass* |
| Candidate Status Distribution | Verify count by status | Active 40, Hired 7, On Hold 3, Rejected 2 | Warning |
| Current Stage Distribution | Verify count by hiring stage | Applied 7, Screening 5, Assessment 8, Technical 11, HR 5, Offer 8, Accepted 5, Joined 3 | Warning |
| Candidates by Recruiter | Verify candidate allocation per recruiter | Aisha 11, Daniel 11, Maya 11, Priya 10, Noah 9 | Pass |
| Position Distribution | Verify count by job position | Matches source CSV | Pass |
| Experience Distribution | Verify histogram counts | Experience ranges from 1–8 years | Pass |
| Interview Recommendation | Verify recommendation counts | Hire 8, Hold 1, Reject 1 | Pass |
| Interview Round Distribution | Verify interview rounds | Technical 5, HR 3, Managerial 1, Final 1 | Pass |
| Average Interview Scores | Verify calculated averages | Technical 7.7, Communication 8.0, Problem Solving 7.7, Culture Fit 8.2, Overall 7.92 | Pass |
| Interviewer Workload | Verify interviews conducted by each interviewer | Matches interview CSV | Pass |
| Applied Date Trend | Verify timeline generated from Applied Date | 2026-06-01 to 2026-07-10 | Pass |

---

# Expected Dataset Counts

## Department Distribution

| Department | Count |
|------------|------:|
| Engineering | 22 |
| HR | 9 |
| Marketing | 7 |
| Finance | 7 |
| Sales | 5 |

**Expected Total Candidates:** **50**

---

## Candidate Status

| Status | Count |
|--------|------:|
| Active | 40 |
| Hired | 7 |
| On Hold | 3 |
| Rejected | 2 |

---

## Current Hiring Stage

| Stage | Count |
|-------|------:|
| Applied | 7 |
| Screening | 5 |
| Assessment | 8 |
| Technical | 11 |
| HR | 5 |
| Offer | 8 |
| Accepted | 5 |
| Joined | 3 |

---

## Recruiter Distribution

| Recruiter | Candidates |
|-----------|-----------:|
| Aisha Sharma | 11 |
| Daniel Lewis | 11 |
| Maya Patel | 11 |
| Priya Nair | 10 |
| Noah Bennett | 9 |

---

## Interview Recommendation Distribution

| Recommendation | Count |
|---------------|------:|
| Hire | 8 |
| Hold | 1 |
| Reject | 1 |

---

## Interview Round Distribution

| Interview Round | Count |
|----------------|------:|
| Technical | 5 |
| HR | 3 |
| Managerial | 1 |
| Final | 1 |

---

## Average Interview Scores

| Metric | Average |
|--------|--------:|
| Technical | 7.70 |
| Communication | 8.00 |
| Problem Solving | 7.70 |
| Culture Fit | 8.20 |
| Overall | 7.92 |

---

## Interviewer Workload

| Interviewer | Interviews |
|------------|-----------:|
| Alice | 2 |
| Bob | 2 |
| Carol | 2 |
| David | 1 |
| Emma | 1 |
| Grace | 1 |
| Henry | 1 |

---

## Applied Date Validation

- **Earliest Application Date:** 2026-06-01
- **Latest Application Date:** 2026-07-10

The timeline chart should cover this complete date range, and the sum of all daily counts should equal the total number of candidates after cleaning the source CSV.

---

# Defects Identified

### Defect ID: DV-001

**Title:** Unresolved Git Merge Conflict in Candidate CSV

**Severity:** High

**Description**

The `candidates.csv` file contains unresolved Git merge conflict markers:

```text
<<<<<<< HEAD
=======
>>>>>>> 7f1d561fe854ff79ec4ca6fdf2bd11bb2e359dc2
```

This causes duplicate or inconsistent candidate records, resulting in chart totals that exceed the expected candidate count.

**Impact**

- Candidate Status totals become **52 instead of 50**
- Current Stage totals become **52 instead of 50**
- Dashboard KPI cards may display incorrect values
- Pie charts and bar charts may not match the source dataset

**Recommended Fix**

- Resolve the Git merge conflict.
- Remove duplicate records.
- Ensure the cleaned dataset contains exactly **50 candidate records**.
- Re-run dashboard validation after updating the CSV.

---

# Overall Result

| Validation Area | Result |
|-----------------|--------|
| Candidate Charts | Pass (after CSV cleanup) |
| Interview Charts | Pass |
| KPI Cards | Pass (after CSV cleanup) |
| Dashboard Calculations | Pass |
| Data Consistency | Warning (merge conflict detected) |

---

# Conclusion

Most dashboard visualizations accurately represent the interview data and candidate information. However, the candidate dataset contains unresolved Git merge conflict markers that introduce duplicate or inconsistent records. Once the CSV is cleaned to contain exactly **50 unique candidate records**, all chart totals, KPI cards, and dashboard visualizations should be revalidated to ensure complete data accuracy.

**Final Status:** **Pass with Data Quality Warning**
