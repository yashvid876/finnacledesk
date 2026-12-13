# Code Generation Plan: Module 3a

## Steps to implement get_my_expense_claims

- [x] **Step 1:** Import `csv` from the standard library (add to imports at top of server.py)

- [x] **Step 2:** Create the input validation model `GetMyExpenseClaimsInput` as an empty Pydantic `BaseModel` class (no fields), placed after `SearchHandbookInput`

- [x] **Step 3:** Add the `@mcp.tool()` decorated function `get_my_expense_claims` that takes only `ctx: Context` as a parameter

- [x] **Step 4:** Write the function's docstring describing what it returns: a JSON list of expense claims for the calling employee, with all fields (claim_id, employee_id, expense_date, vendor, category, amount in rupees, status, decided_by, submitted_on with dates as YYYY-MM-DD), sorted newest first, and stating it takes no input

- [x] **Step 5:** Inside the function, read `asker_id` using `getattr(ctx.request_context.meta, "asker_id", None)`

- [x] **Step 6:** If `asker_id` is `None`, raise `RuntimeError("No asker_id in request meta")`

- [x] **Step 7:** Log the call with `logger.info("get_my_expense_claims called by %s", asker_id)`

- [x] **Step 8:** Open `data/expense_claims.csv` and read it with `csv.DictReader`, collecting rows where `employee_id` matches `asker_id`

- [x] **Step 9:** Sort the matching claims by `submitted_on` in descending order (newest first)

- [x] **Step 10:** Convert each claim's `amount` field from string to integer

- [x] **Step 11:** Return the claims list as a JSON string using `json.dumps(claims, ensure_ascii=False)`

## Post-implementation checks

- [x] Run `uv run pytest tests/test_module3a.py` and verify all tests pass
- [x] Run `uv run tools_check.py --as E017` and verify it lists only EXP-0033
- [x] Run `uv run tools_check.py --as E012` and verify it lists EXP-0031 and EXP-0027
- [x] Run `uv run check.py` and verify every line passes
