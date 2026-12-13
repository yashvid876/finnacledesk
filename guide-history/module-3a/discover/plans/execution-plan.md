# Execution Plan: Module 3a

## Files to change

**1. finnacle_mcp_server/server.py**
- Add an empty Pydantic model `GetMyExpenseClaimsInput` with no fields (following the pattern of `SearchHandbookInput`)
- Add the `get_my_expense_claims` function decorated with `@mcp.tool()`
- Inside the function:
  - Read `asker_id` from `ctx.request_context.meta` using `getattr()`
  - Raise `RuntimeError` if `asker_id` is `None`
  - Read `data/expense_claims.csv` using Python's `csv.DictReader`
  - Filter claims where `employee_id` matches the asker
  - Sort by `submitted_on` descending
  - Convert amounts from strings to integers
  - Return as JSON string with `json.dumps()`
  - Log the call to standard error with `logger.info()`

## Tests to run

1. **Unit tests:** `uv run pytest tests/test_module3a.py` — verifies all six functional requirements
2. **Manual check as E017:** `uv run tools_check.py --as E017` — should list only EXP-0033
3. **Manual check as E012:** `uv run tools_check.py --as E012` — should list EXP-0031 and EXP-0027
4. **Integration check:** `uv run check.py` — confirms the desk still works end-to-end

## What we will NOT do

- Change `mcp_runtime.py`, `tests/test_module3a.py`, or the data files (they are given and locked)
- Add validation for employee existence in `employees.csv` (FR6 requires returning `[]` for unknown employees)
- Add pagination (the dataset is small: 6 claims total)
- Create a separate module or helper file (the tool is one function in `server.py`)
- Build the agent that decides when to call this tool (that's part 3b, a later module)

## Work estimate

One unit of work: add one tool function to an existing MCP server.
