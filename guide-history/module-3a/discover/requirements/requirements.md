# Requirements: Module 3a - Employee Expense Claims Tool

## Goal

Add a tool to the MCP server that lets an employee see their own expense claims. The tool enforces data isolation: an employee sees only their claims, never another employee's claims, no matter how the question is worded.

## Functional Requirements

### FR1: Tool returns only the asker's claims
The tool `get_my_expense_claims` reads the employee ID from the system (the request's `_meta.asker_id` field) and returns only that employee's claims from `data/expense_claims.csv`. It never accepts the employee ID as an input argument.

**Test:** Call the tool as E017; verify it returns only EXP-0033. Call it as E012; verify it returns only EXP-0027 and EXP-0031.

### FR2: Claims are sorted newest first
The tool returns claims sorted by `submitted_on` descending, so the most recent claim is first.

**Test:** Call the tool as E012; verify the returned list is `["EXP-0031", "EXP-0027"]` (EXP-0031 was submitted 2026-12-02, EXP-0027 was submitted 2026-11-21).

### FR3: Each claim includes all CSV fields
Each returned claim is a JSON object with these fields from the CSV: `claim_id`, `employee_id`, `expense_date`, `vendor`, `category`, `amount` (as a number, in rupees), `status`, `decided_by`, and `submitted_on` (dates as YYYY-MM-DD strings).

**Test:** Check that the returned claim for E017 has all eight fields and `expense_date` is `"2026-12-07"`.

### FR4: The tool accepts no inputs
The tool's input schema has no properties, so the AI model has no way to name an employee. This is enforced with a Pydantic model that accepts no fields.

**Test:** List the tool's schema; verify `inputSchema.properties` is empty or absent.

### FR5: Calls without an asker are refused
If the request's `_meta` has no `asker_id`, the tool raises a `RuntimeError` with a message that says "asker" is missing.

**Test:** Call the tool with no `_meta`; verify it returns an error with "asker" in the message (case-insensitive).

### FR6: Unknown employees get an empty list
If the asker's employee ID is not in `expense_claims.csv`, the tool returns an empty list `[]`.

**Test:** Call the tool as E999 (not in the data); verify it returns `[]`.

## Guardrails

**G1: The model never chooses whose claims to fetch**  
The tool's input schema is empty. The employee ID comes from the system only, read inside the tool with `getattr(ctx.request_context.meta, "asker_id", None)`. Code enforces this by giving the tool zero parameters.

**G2: The server never breaks the MCP protocol**  
Logging goes to standard error only (`logger.info()`), never `print()`, because the MCP server uses standard output to talk to the desk. A single print would break the connection.

## How requirements are tested

- **Unit tests:** `uv run pytest tests/test_module3a.py` checks all six functional requirements.
- **Manual check:** `uv run tools_check.py --as E017` and `--as E012` show the tool returns the right claims through the full MCP flow.
- **Integration check:** `uv run check.py` confirms the desk still works end-to-end.
