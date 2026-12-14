# Execution Plan: Module 4

## Files to Change

### 1. `claim_rules.py`
**Change:** Fill in the `decide_claim()` function body (currently raises `NotImplementedError`).

**What goes in:**
- Helper function `_normalize_vendor(vendor: str) -> str` to convert a vendor name to uppercase and collapse multiple spaces to one space
- Helper function `_format_amount(amount: float) -> str` to format rupees with comma separators: `_format_amount(2500.0)` → "₹2,500"
- Build the duplicate-detection set from `earlier_claims` at the start: `{(_normalize_vendor(c["vendor"]), c["expense_date"]) for c in earlier_claims}`
- Check FIN-001: look up the grade in `rules["meal_limit"]`, compare amount, record the check
- Check FIN-003: parse `expense_date` as a date with `date.fromisoformat()`, calculate age as `(today - expense_date).days`, compare to `rules["max_age_days"]`, record the check
- Check FIN-008: normalize the claim's vendor, check if `(normalized_vendor, expense_date)` is in the duplicate set, record the check
- Determine decision and decided_by based on which checks passed (FIN-008 refusal wins, then FIN-003, then manager review if any check failed, else approved with AUTO-001)
- Return the result dict

**Lines changed:** Approximately 50-60 lines added (the function body), replacing the one-line `raise NotImplementedError(...)`.

## Tests to Write
None. The locked tests in `tests/test_module4.py` cover all requirements. We will verify the implementation by running those tests.

## Tests to Run

### Unit tests
- `uv run pytest tests/test_module4.py -v`: must show 11 passed
- `uv run pytest`: must pass all tests including earlier modules

### Integration test
- `uv run ask.py --receipt receipts/RC-14.png --as E012`: reads the receipt, shows what was read, waits for confirmation
- `uv run ask.py "Yes, file it" --as E012`: files the claim, must respond "Approved automatically (AUTO-001)"

### Code quality
- `uv run check.py`: must pass every line (formatting, linting, type hints)

## What We Will Not Do
- Change any other file: `claim_decision.py`, `tests/test_module4.py`, or any given file remains as-is
- Add automatic approval logic: that's already in `claim_decision.py` with the AUTO-001 guardrails (meal category, no order phrases, under ₹2,000)
- Add logging or error messages: the function returns a decision dict; `claim_decision.py` and the handler format the response
- Add extra validation: we assume inputs are valid (the grade is a string, the amount is a number, dates are well-formed) because they were validated when the claim was created
- Write extra tests: the locked tests are sufficient; if we want to add tests later, they go in a new file

## Summary
This is a one-file, one-function change. We fill in `decide_claim()` with about 50 lines of plain Python: two helper functions, three rule checks with a check dict for each, decision logic based on which checks passed, and a return statement. The locked tests verify correctness; the integration test verifies end-to-end behavior through the chat page.
