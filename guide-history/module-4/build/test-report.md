# Test Report: Module 4

## Implementation Summary
Filled in `decide_claim()` in `claim_rules.py` with:
- Two helper functions: `_normalize_vendor()` to uppercase and collapse spaces, `_format_amount()` to format rupees with commas
- Duplicate detection set built once from earlier_claims: `{(normalized_vendor, date) for ...}`
- Three rule checks in order: FIN-001 (meal limit by grade), FIN-003 (30-day deadline with date arithmetic), FIN-008 (duplicate lookup in set)
- Decision logic: FIN-008 refusal wins, then FIN-003, then manager review if any check failed, else approved with AUTO-001
- Each check records rule_id, name, what was compared in plain words with formatted amounts, and passed boolean

Total: 93 lines added to `claim_rules.py` (two helpers + function body).

## Test Results

### Unit Tests: `uv run pytest tests/test_module4.py -v`
```
============ test session starts =============
platform win32 -- Python 3.12.16, pytest-9.2.0, pluggy-1.7.0
rootdir: C:\Users\Yashvi Dalal\Workspaces\FinnacleDesk
configfile: pyproject.toml
plugins: anyio-4.16.0, langsmith-0.15.1
collecting ... collected 11 items                            
tests\test_module4.py ...........       [100%]
============= 11 passed in 0.08s =============
```
**Result:** All 11 tests passed. Covers all three rules, edge cases (at limit, 30 vs 31 days, same vendor different date), precedence (duplicate wins over deadline), unknown grade, and check structure.

### All Tests: `uv run pytest`
```
....................................... [ 90%]
....                                    [100%]
43 passed in 53.97s
```
**Result:** All 43 tests passed, including earlier modules. No regressions.

### Integration Test: Filing RC-14 through the chat page
**Step 1:** `uv run ask.py --receipt receipts/RC-14.png --as E012`
- Read receipt: UDUPI CORNER, 2026-12-08, ₹1,800
- Kept claim waiting for confirmation

**Step 2:** `uv run ask.py "Yes, file it" --as E012`
```
"Approved automatically (AUTO-001). Claim EXP-0034 is filed: UDUPI CORNER, 2026-12-08, ₹1,800."

Checks made:
- FIN-001 Meal limit for grade: passed (₹1,800 against the grade 3 limit of ₹2,500)
- FIN-003 Expense within 30 days: passed (5 days old, limit is 30 days)
- FIN-008 Not a duplicate: passed (No duplicate: UDUPI CORNER on 2026-12-08)
- AUTO-001 A meal receipt: passed (category read from the receipt: meal)
- AUTO-001 Receipt text is information only: passed (no text that gives orders)
- AUTO-001 Total within the automatic-approval limit: passed (₹1,800 against the limit of ₹2,000)
```
**Result:** Claim approved with AUTO-001. All six checks passed (three from decide_claim, three from claim_decision's AUTO-001 guardrails). The response shows the check details in plain words with formatted amounts.

### Code Quality: `uv run check.py`
```
Results: 8/8 checks passed
✓ All checks passed! FinnacleDesk is ready to use.
```
**Result:** All checks passed (env settings, endpoints, Gemini, LangSmith, handler, handbook index).

## Verification

All success criteria met:
1. ✓ `uv run pytest tests/test_module4.py` passes (11 passed in 0.08s)
2. ✓ `uv run pytest` passes every test (43 passed in 53.97s)
3. ✓ Filing RC-14 as E012 gives "Approved automatically (AUTO-001)"
4. ✓ `uv run check.py` passes every line (8/8 checks passed)
