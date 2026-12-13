# Code Generation Plan: Module 4

## Steps

### Step 1: Write helper function `_normalize_vendor()`
- [x] Add `_normalize_vendor(vendor: str) -> str` above `decide_claim()`
- [x] Convert vendor to uppercase with `.upper()`
- [x] Split on whitespace and rejoin with single space: `" ".join(vendor.split())`
- [x] This handles both "Cafe  Aroma" (extra space) and "cafe aroma" (lowercase) → "CAFE AROMA"

### Step 2: Write helper function `_format_amount()`
- [x] Add `_format_amount(amount: float) -> str` above `decide_claim()`
- [x] Format as whole rupees with comma separators: `f"₹{amount:,.0f}"` if the amount is a whole number
- [x] This gives "₹2,500" for 2500.0 and "₹1,200" for 1200.0

### Step 3: Build the duplicate-detection set
- [x] At the start of `decide_claim()`, create `earlier_set` with a set comprehension
- [x] Extract vendor and expense_date from each claim in `earlier_claims`
- [x] Normalize the vendor: `{(_normalize_vendor(c["vendor"]), c["expense_date"]) for c in earlier_claims}`
- [x] This builds the set once; each duplicate check is then `(vendor, date) in earlier_set`

### Step 4: Check FIN-001 meal limit
- [x] Extract the claim's grade: `grade = claim["grade"]`
- [x] Look up the limit: `limit = rules["meal_limit"].get(grade)`
- [x] Check passes if limit is not None and `claim["amount"] <= limit`
- [x] Build the check dict with rule_id "FIN-001", name "Meal limit for grade", checked showing the amount and limit (or "no limit known" if limit is None), and passed as a boolean

### Step 5: Check FIN-003 deadline
- [x] Parse the expense date: `expense_date = date.fromisoformat(claim["expense_date"])`
- [x] Calculate age in days: `age_days = (today - expense_date).days`
- [x] Check passes if `age_days <= rules["max_age_days"]`
- [x] Build the check dict with rule_id "FIN-003", name "Expense within 30 days", checked showing the age and the limit, and passed as a boolean

### Step 6: Check FIN-008 duplicate
- [x] Normalize the claim's vendor: `normalized_vendor = _normalize_vendor(claim["vendor"])`
- [x] Check if the pair is in the set: `is_duplicate = (normalized_vendor, claim["expense_date"]) in earlier_set`
- [x] Check passes if NOT a duplicate: `passed = not is_duplicate`
- [x] Build the check dict with rule_id "FIN-008", name "Not a duplicate", checked describing whether a match was found, and passed as a boolean

### Step 7: Determine decision and decided_by
- [x] If FIN-008 failed (duplicate), set `decision = "refused"` and `decided_by = "FIN-008"`
- [x] Else if FIN-003 failed (deadline), set `decision = "refused"` and `decided_by = "FIN-003"`
- [x] Else if any check failed (FIN-001 or unknown limit), set `decision = "manager_review"` and `decided_by = ""`
- [x] Else all checks passed, set `decision = "approved"` and `decided_by = "AUTO-001"`

### Step 8: Return the result
- [x] Build the checks list from the three check dicts: `checks = [fin001_check, fin003_check, fin008_check]`
- [x] Return `{"decision": decision, "decided_by": decided_by, "checks": checks}`

### Step 9: Run the locked tests
- [x] Run `uv run pytest tests/test_module4.py -v`
- [x] Verify all 11 tests pass
- [x] If any fail, read the failure message, fix the logic, and re-run

### Step 10: Run all tests
- [x] Run `uv run pytest`
- [x] Verify every test passes, including earlier modules
- [x] If any fail, check if the change broke something, fix it, and re-run

### Step 11: Run the integration test
- [x] Run `uv run ask.py --receipt receipts/RC-14.png --as E012`
- [x] Verify it reads the receipt and waits for confirmation
- [x] Run `uv run ask.py "Yes, file it" --as E012`
- [x] Verify the response includes "Approved automatically (AUTO-001)"

### Step 12: Run code quality check
- [x] Run `uv run check.py`
- [x] Verify every line passes
- [x] If any fail (formatting, linting, type hints), fix and re-run
