# Requirements Verification Questions — Module 5

Before writing the requirements document, I need to verify a few details:

## Question 1: Token format validation
When checking a token's form in `check_token()`, should the claim ID pattern be strictly validated (e.g., must match `EXP-\d+`), or is any claim ID format acceptable as long as it has no dots?

**Options:**
- A. Strictly validate: claim ID must match the pattern `EXP-\d+` (e.g., EXP-0035)
- B. Accept any claim ID format without dots
- C. Accept any claim ID format, including those with dots
- D. Other (please describe)

**Recommended:** A — The tests use `EXP-\d+` format, and the docstring example shows `EXP-0035`. Strict validation prevents accepting malformed tokens.

[Answer]:A

## Question 2: Expired token behavior
When a token is expired (now >= expiry), should `check_token()` return the claim_id and decision even though the outcome is "expired"?

**Options:**
- A. Return the claim_id and decision (e.g., `("expired", "EXP-0035", "approve")`)
- B. Return empty strings for claim_id and decision (e.g., `("expired", "", "")`)
- C. Other (please describe)

**Recommended:** A — The test `test_an_expired_link_is_refused` shows the function returning the claim_id and decision even when expired. This helps with logging and debugging.

[Answer]:A

## Question 3: Edge case for expiry time
Is a token expired when `now == expires_at`, or only when `now > expires_at`?

**Options:**
- A. Expired when `now >= expires_at` (at or after)
- B. Expired when `now > expires_at` (strictly after)
- C. Other (please describe)

**Recommended:** A — The docstring says "now is at or after the expiry", and the test checks `check_token(make_token("EXP-0035", "reject", NOW, KEY), KEY, NOW)[0] == "expired"` which confirms NOW == expires_at should be expired.

[Answer]:A

## Assumptions

1. **Token components are separated by exactly one dot:** The token format is `claim_id.decision.expiry.signature` with exactly 3 dots, creating 4 parts.

2. **Signature is always lowercase hex:** The `sign()` function returns 64 lowercase hexadecimal characters (0-9, a-f).

3. **Decision validation:** The decision must be exactly "approve" or "reject" (case-sensitive).

4. **Expiry is a positive integer:** The expiry timestamp is a string of 1 to 12 digits representing seconds since Unix epoch.

5. **Database constraint:** The `record_decision()` function assumes the claims table has the columns `claim_id`, `status`, and `decided_by`.

6. **UTF-8 encoding:** When computing the HMAC signature, the payload string is encoded as UTF-8.
