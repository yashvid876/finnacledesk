# Code Generation Plan — Module 5

## Steps

- [x] **Step 1:** Import required modules at the top of `links.py` (add `import hmac` and `import hashlib`).

- [x] **Step 2:** Implement `sign(payload: str, key: bytes) -> str`:
  - Encode the payload as UTF-8
  - Compute HMAC-SHA256 using `hmac.new(key, payload_bytes, hashlib.sha256)`
  - Return the digest as 64 lowercase hexadecimal characters using `.hexdigest()`

- [x] **Step 3:** Implement `make_token(claim_id: str, decision: str, expires_at: int, key: bytes) -> str`:
  - Build the payload: `f"{claim_id}.{decision}.{expires_at}"`
  - Call `sign(payload, key)` to get the signature
  - Return the full token: `f"{payload}.{signature}"`

- [x] **Step 4:** Implement `check_token(token: str, key: bytes, now: int) -> tuple[str, str, str]`:
  - Split the token on `.` and verify it has exactly 4 parts
  - Extract claim_id, decision, expiry_str, and signature
  - Validate the claim_id matches the pattern `EXP-\d+` (using regex or manual check)
  - Validate the decision is exactly "approve" or "reject"
  - Validate the expiry_str is 1 to 12 digits
  - Validate the signature is exactly 64 hexadecimal characters (0-9, a-f)
  - If any validation fails, return `("invalid", "", "")`
  - Recompute the expected signature by calling `sign(f"{claim_id}.{decision}.{expiry_str}", key)`
  - Compare signatures using `hmac.compare_digest(signature, expected_signature)`
  - If signatures don't match, return `("invalid", "", "")`
  - Convert expiry_str to int and check if `now >= expiry`
  - If expired, return `("expired", claim_id, decision)`
  - Otherwise return `("ok", claim_id, decision)`

- [x] **Step 5:** Implement `record_decision(conn: sqlite3.Connection, claim_id: str, new_status: str) -> bool`:
  - Execute one UPDATE statement: `UPDATE claims SET status = ?, decided_by = ? WHERE claim_id = ? AND status = ?`
  - Parameters: `(new_status, "manager", claim_id, "manager_review")`
  - Get the row count from `cursor.rowcount`
  - Return `True` if rowcount is 1 (first click), `False` if rowcount is 0 (already decided)
  - Do not call `commit()` or `rollback()`

- [x] **Step 6:** Run `uv run pytest tests/test_module5.py` and verify all tests pass.

- [x] **Step 7:** Run `uv run pytest` to verify all earlier tests still pass.

- [x] **Step 8:** Run `uv run approvals.py list` to show the waiting claim with links (file RC-10 as E013 if needed).

- [x] **Step 9:** Run `uv run approvals.py decide "<approve link>"` twice to test first-click-wins.

- [x] **Step 10:** Run `uv run check.py` and verify all checks pass.
