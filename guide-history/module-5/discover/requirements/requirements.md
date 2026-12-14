# Requirements — Module 5: Signed Links and "First Click Wins"

## Goal
Implement four functions in `links.py` that create and verify cryptographically signed approval links, ensuring no link can be forged and no claim can be decided twice.

## Functional Requirements

### FR1: Generate HMAC-SHA256 signatures
`sign(payload, key)` computes an HMAC-SHA256 signature over the payload string using the secret key, returning 64 lowercase hexadecimal characters.
**Test:** Call `sign("EXP-0035.approve.1800172800", KEY)` and verify it returns the expected hex string; different payloads or keys produce different signatures.

### FR2: Create signed tokens
`make_token(claim_id, decision, expires_at, key)` assembles a token in the format `claim_id.decision.expires_at.signature`, where the signature covers the first three parts.
**Test:** The token has exactly 4 parts separated by dots; splitting on "." yields the original claim_id, decision, and expiry, plus a 64-character hex signature.

### FR3: Validate token format and signature
`check_token(token, key, now)` returns `("ok", claim_id, decision)` if the token is well-formed (claim ID matches `EXP-\d+`, decision is "approve" or "reject", expiry is 1-12 digits, signature is 64 hex chars) and the signature matches. Returns `("invalid", "", "")` if the form is wrong or the signature doesn't match (compared with `hmac.compare_digest`).
**Test:** A good token returns "ok"; changing any character, using a different key, or malformed input returns "invalid".

### FR4: Check token expiry
`check_token()` returns `("expired", claim_id, decision)` if `now >= expires_at`, even if the signature is valid.
**Test:** A token with `expires_at = now - 1` or `expires_at = now` returns "expired"; `expires_at = now + 1` returns "ok".

### FR5: Record the first decision only
`record_decision(conn, claim_id, new_status)` runs one UPDATE statement that sets `status = new_status` and `decided_by = 'manager'` WHERE `claim_id` matches AND `status = 'manager_review'`. Returns `True` if one row changed (this was the first click), `False` if zero rows changed (already decided). Does not commit.
**Test:** First call returns True and updates the row; second call with a different status returns False and changes nothing; a claim not in `manager_review` status is never changed.

## Guardrails

**G1: No forgery**  
The signature is HMAC-SHA256, which requires the secret key. Changing even one character in the claim ID, decision, or expiry invalidates the signature. Code enforces this by recomputing the signature and comparing with `hmac.compare_digest`, which prevents timing attacks where an attacker measures how long the comparison takes to guess the signature byte by byte.

**G2: No replay after expiry**  
A token at or after its expiry timestamp is refused with outcome "expired". Code enforces this by comparing `now >= expires_at`.

**G3: First decision is final**  
Two concurrent clicks cannot both succeed. Code enforces this with one UPDATE whose WHERE clause includes `status = 'manager_review'`. SQLite's row-level locking ensures only one UPDATE can find a matching row; the other sees zero rows changed and returns False.

**G4: No transaction control in record_decision()**  
`record_decision()` does not call commit or rollback; `approvals.py` manages the transaction. This allows the caller to roll back if other steps fail.

**G5: Secret key never exposed**  
The key is never printed, logged, or committed. It is passed as a parameter to the functions, and the functions never write it anywhere. The file `data/approval.key` is already in `.gitignore`.
