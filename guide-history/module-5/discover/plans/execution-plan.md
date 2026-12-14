# Execution Plan — Module 5

## Files to change

**`links.py`** — Fill in the four functions:
1. `sign()`: compute HMAC-SHA256 signature
2. `make_token()`: assemble the four-part token
3. `check_token()`: validate format, signature, and expiry
4. `record_decision()`: guarded UPDATE for first-click-wins

No other files will be changed.

## Tests to run

1. **`uv run pytest tests/test_module5.py`** — The locked tests for this module (10 tests covering signature generation, token creation, validation, expiry, and first-click-wins).

2. **`uv run pytest`** — All tests including earlier modules, to ensure nothing broke.

3. **`uv run approvals.py list`** — Show a waiting claim with Approve and Reject links (RC-10 from Module 4, or file it if needed).

4. **`uv run approvals.py decide "<approve link>"`** — Record the decision and verify "Decision recorded: approved", then run again to verify "Decision already recorded".

5. **`uv run check.py`** — All quality checks (style, imports, etc.).

## What we will not do

- We will not change `approvals.py`, `approval_pages.py`, or `tests/test_module5.py` (they are given and locked).
- We will not add new features beyond the four required functions.
- We will not modify how the secret key is stored or loaded (that's already in `approvals.py`).
- We will not add logging or printing inside the functions (guardrail G5: key never exposed).
- We will not create a web interface test (the terminal commands and pytest are sufficient).

## Work scope

This is one unit of work: implement four small, pure functions that use Python's standard library (`hmac`, `hashlib`, `sqlite3`). The functions are independent cryptographic and database operations with no external dependencies.
