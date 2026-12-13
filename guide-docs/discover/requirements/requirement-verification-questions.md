# Requirement Verification Questions: Module 3a

These questions clarify design choices where the module prompt leaves room for interpretation.

---

## Q1: How should the tool handle missing or empty asker_id?

**A)** Raise a ValueError with message "asker_id is required"  
**B)** Raise a RuntimeError with message "No asker_id in request meta"  
**C)** Return an empty list of claims  
**D)** Other (please describe)

**Recommended:** B — RuntimeError matches how the system treats request problems, and the message is specific.

[Answer]:B

---

## Q2: What should the tool return for an employee who exists but has no claims?

**A)** An empty list `[]`  
**B)** An error message  
**C)** A special JSON object like `{"claims": [], "message": "No claims found"}`  
**D)** Other (please describe)

**Recommended:** A — An empty list is the simplest and most consistent with "returns claims... newest first."

[Answer]:"An empty list, as the test expects."

---

## Q3: Should the tool verify the asker exists in employees.csv?

**A)** Yes, raise an error if the asker_id is not in employees.csv  
**B)** No, just return an empty list if no claims match  
**C)** Other (please describe)

**Recommended:** B — The test expects an empty list for E999 (unknown employee). Verifying employee existence adds complexity the module doesn't require.

[Answer]:B

---

## Q4: What fields from expense_claims.csv should the tool return?

**A)** All fields in the CSV (claim_id, employee_id, expense_date, vendor, category, amount, status, decided_by, submitted_on)  
**B)** Only the fields the test checks (claim_id, employee_id, expense_date, vendor, category, amount, status, submitted_on)  
**C)** Other (please describe)

**Recommended:** A — Return all fields unless there's a privacy reason not to. The test checks a subset, but a client might need decided_by.

[Answer]:"Every column in data/expense_claims.csv."

---

## Q5: How should dates be formatted in the returned JSON?

**A)** YYYY-MM-DD strings, as they appear in the CSV  
**B)** ISO 8601 timestamps like 2026-12-07T00:00:00Z  
**C)** Other (please describe)

**Recommended:** A — The test expects `"2026-12-07"`, and the module prompt says "dates as YYYY-MM-DD".

[Answer]:"YYYY-MM-DD, as in the file."

---

## Q6: How should amounts be represented in the JSON?

**A)** Numbers like `4200`  
**B)** Strings like `"4200"` to preserve precision  
**C)** Formatted strings like `"₹4200"` or `"4200 rupees"`  
**D)** Other (please describe)

**Recommended:** A — Numbers are easier to work with in code. The description says "amounts in rupees" to explain the unit, not the format.

[Answer]:A

---

## Assumptions

1. **CSV column names match exactly:** The code will use `claim_id`, `employee_id`, `expense_date`, etc., as in the CSV header.

2. **Sorting by submitted_on:** "Newest first" means sort by `submitted_on` descending, because that's when the claim entered the system.

3. **No pagination:** The tool returns all claims for one employee. The dataset is small (6 claims total), so pagination isn't needed.

4. **CSV is well-formed:** The code doesn't need defensive parsing for malformed CSV. The data files are given and synthetic.

5. **Tool lives in server.py only:** No new module or helper file is needed; the tool function goes directly in `finnacle_mcp_server/server.py`.
