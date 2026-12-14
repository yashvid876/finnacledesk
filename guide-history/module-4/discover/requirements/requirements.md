# Requirements: Module 4 — decide_claim()

## Goal
Implement `decide_claim()` in `claim_rules.py` to decide whether a confirmed expense claim should be approved, refused, or sent to a manager for review. The decision applies three business rules in plain Python code with no AI call, no file access, no database query, and no clock, making it fast to test and impossible to fool with prompt injection.

## Functional Requirements

### FR1: Check FIN-001 meal limit by grade
The claim's amount must be at or under the meal limit for the employee's grade. The rule card defines limits for grades "1", "2", and "3". If the amount is at or under the limit, the check passes. If over, or if the grade has no known limit (empty string or not in the rule card), the check fails and the claim goes to manager review.

**Test:** A grade 3 employee claiming ₹2,500 passes; ₹2,501 fails and goes to manager review. A grade 2 employee claiming ₹1,800 passes; a grade 1 employee claiming the same amount fails. An employee with no grade (empty string) goes to manager review.

### FR2: Check FIN-003 deadline (30 days)
The claim's expense date must be at most 30 days old, calculated as `today - expense_date` in calendar days. 30 days or less passes; 31 or more fails and the claim is refused with `decided_by` "FIN-003". A future date (negative age) passes because a negative number is ≤ 30.

**Test:** An expense dated 30 days ago passes. An expense dated 31 days ago is refused with decided_by "FIN-003".

### FR3: Check FIN-008 duplicate detection
The claim is a duplicate if an earlier claim from the same employee has the same vendor and expense date. Vendor names are compared case-insensitively with extra spaces collapsed: "Cafe  Aroma" matches "CAFE AROMA". Build a set of `(normalized_vendor, date)` pairs from `earlier_claims` once at the start, so each duplicate check is a single lookup. If a duplicate is found, refuse the claim with `decided_by` "FIN-008".

**Test:** A claim for "Cafe  Aroma " on 2026-12-07, when an earlier claim exists for "CAFE AROMA" on the same date, is refused with decided_by "FIN-008". The same vendor on a different date is not a duplicate.

### FR4: Decision precedence
Check all three rules in order (FIN-001, FIN-003, FIN-008) and record every check. If a duplicate is found, refuse with FIN-008 regardless of the other rules. Otherwise, if the deadline failed, refuse with FIN-003. Otherwise, if any check failed (amount over limit or no known limit), send to manager review. Only if all three checks pass, approve with `decided_by` "AUTO-001".

**Test:** A claim that is both a duplicate and 60 days old is refused with decided_by "FIN-008" (duplicate wins).

### FR5: Return structure
Return `{"decision": ..., "decided_by": ..., "checks": [...]}` where decision is "approved", "refused", or "manager_review"; decided_by is "AUTO-001" (approved), "FIN-003" or "FIN-008" (refused), or "" (manager review); and checks is a list of three dicts, each with `{"rule_id": ..., "name": ..., "checked": ..., "passed": bool}`. The "checked" field shows what was compared in plain words, with amounts formatted as whole rupees with commas and the rupee symbol: "₹1,200 against the grade 3 limit of ₹2,500".

**Test:** Every decision includes three checks. Each check has a non-empty "checked" string and a boolean "passed".

## Guardrails

### G1: Pure function
`decide_claim()` makes no AI call, reads no file, queries no database, and uses no clock. Everything it needs arrives as arguments. This makes it fast to test (no setup, no mocks, no keys), deterministic (same inputs always give the same result), and safe from prompt injection (the decision logic can't be talked into ignoring a rule).

**Enforced by:** The function signature and the locked tests, which pass all inputs as arguments and run with no .env file, no database, and no network.

### G2: Conservative on approval
Anything not clearly fine goes to manager review, never to approval. For example, an amount over the limit or a grade with no known limit goes to manager review. Only a claim that passes all three rules can be approved. This ensures a human reviews edge cases and unusual data.

**Enforced by:** The decision logic checks all three rules and approves only when all pass. The tests verify that over-limit and unknown-grade claims go to manager review, not approval.

### G3: Data integrity over policy
If a claim violates both a data integrity rule (duplicate) and a policy rule (deadline), the data integrity rule wins: duplicates are refused under FIN-008, even if they also fail FIN-003. This signals that the duplicate must be investigated (is it fraud, or a correction of an earlier filing?).

**Enforced by:** The decision logic checks for duplicates last and refuses with FIN-008 if found, regardless of earlier failures. The test `test_a_duplicate_wins_over_the_deadline` verifies this.

### G4: Dates are compared as dates, not text
The deadline check parses the expense date as a `datetime.date` and calculates the age in days with date arithmetic. Comparing dates as text ("2026-11-08" > "2026-11-09") would give the wrong result.

**Enforced by:** Using `date.fromisoformat()` to parse the string date and `(today - expense_date).days` to calculate the age.

## How Requirements Are Tested

- **Unit tests:** `tests/test_module4.py` has 11 tests covering each rule, edge cases (exactly at limit, 30 vs 31 days, same vendor different date), precedence, and check structure. All must pass.
- **Integration test:** File a claim through the chat page with `uv run ask.py --receipt receipts/RC-14.png --as E012`, then confirm with `uv run ask.py "Yes, file it" --as E012`. The result must be "Approved automatically (AUTO-001)".
- **Existing tests:** `uv run pytest` must pass every test from earlier modules, showing that the new code doesn't break existing behavior.
- **Code quality:** `uv run check.py` must pass, checking formatting, linting, and type hints.
