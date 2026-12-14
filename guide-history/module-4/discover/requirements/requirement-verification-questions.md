# Requirement Verification Questions: Module 4

## Question 1: Order of rule checking
When a claim fails multiple rules (for example it's both a duplicate and past the deadline), which rule should `decided_by` report?

**A.** Report the first rule that failed, in the order FIN-001, FIN-003, FIN-008  
**B.** Report FIN-008 (duplicate) if it failed, otherwise FIN-003 (deadline), regardless of FIN-001  
**C.** Report the most severe failure (duplicate > deadline > over limit)  
**D.** Other (please describe)

**Recommended:** B — The test `test_a_duplicate_wins_over_the_deadline` shows that FIN-008 takes precedence over FIN-003. The module's context emphasizes duplicates are a data integrity concern, while the deadline is a policy rule.

[Answer]:"Yes, record all three checks. If a claim is both a duplicate and late, refuse it under FIN-008."

---

## Question 2: Vendor normalization for duplicate detection
How should we normalize vendor names for the duplicate check?

**A.** Convert to lowercase, collapse multiple spaces to one, strip leading and trailing spaces  
**B.** Convert to lowercase, remove all spaces  
**C.** Case-insensitive comparison only, preserve spaces  
**D.** Other (please describe)

**Recommended:** A — The docstring example shows "Cafe  Aroma" matching "CAFE AROMA", which means case-insensitive and collapsing extra spaces. This catches duplicates even if one receipt's OCR read the vendor with extra spaces.

[Answer]:"Change both names to capitals and remove extra spaces before comparing them. Build a set of (vendor, date) pairs once from the earlier claims, and look each new claim up in it."

---

## Question 3: Expense date format in earlier_claims
The claim's expense_date is a string "YYYY-MM-DD", but should we assume earlier_claims also has dates in that format, or could they be date objects?

**A.** earlier_claims has expense_date as strings "YYYY-MM-DD"  
**B.** earlier_claims has expense_date as datetime.date objects  
**C.** Could be either; parse defensively  
**D.** Other (please describe)

**Recommended:** A — The test shows earlier claims with string dates like "2026-12-07". The function signature's docstring describes expense_date as "YYYY-MM-DD", and `claim_decision.py` loads from the database which would store dates as text.

[Answer]:A

---

## Question 4: Checks list content
Each check should have rule_id, name, checked, and passed. Should the "checked" string show both sides of the comparison, or just the values?

**A.** Show both: "₹2600 against limit of ₹2500"  
**B.** Show only the claim's value: "₹2600"  
**C.** Show a complete sentence: "Amount ₹2600 exceeds the grade 3 meal limit of ₹2500"  
**D.** Other (please describe)

**Recommended:** A — The test `test_each_check_says_what_was_compared` asserts that each check has "checked" content, and `claim_decision.py` shows examples like "₹2600 against the limit of ₹2000". Showing both sides makes the decision auditable: someone reading the check can see exactly what was compared.

[Answer]:"What was compared, in plain words, with amounts as whole rupees with commas, for example '₹1,200 against the grade 3 limit of ₹2,500'."

---

## Question 5: What if the claim's expense_date is in the future?
Should a claim dated tomorrow or next week be approved, refused, or sent to manager review?

**A.** Approve it (it's within 30 days)  
**B.** Refuse it (FIN-003: age calculation gives a negative number, which isn't "at most 30 days")  
**C.** Send to manager review (unusual case)  
**D.** Other (please describe)

**Recommended:** A — The rule says "at most max_age_days old", which means the age in days must be ≤ 30. A future date has a negative age, which is ≤ 30, so it passes. Refusing would be wrong because the rule doesn't say "refuse if future". If a future date is a data error, the manager can catch it in later review.

[Answer]:"A-Today (the course date) minus the expense date: 30 days passes, 31 fails and is refused under FIN-003."

---

## Assumptions

1. **The grade string is exactly as it appears in the rule card:** "1", "2", or "3", or "" if unknown. No leading zeros, no "Grade 3" text.

2. **Amount is always a positive number:** The tests use positive amounts, and a negative or zero amount would be caught elsewhere (receipt reading, correction flow).

3. **All earlier_claims are already filed:** They passed all checks when they were filed, so we don't need to validate them again. We only check if the new claim duplicates one of them.

4. **Date parsing:** We'll use `date.fromisoformat(expense_date)` to parse the string date, which raises ValueError if the format is wrong. That error would indicate a bug elsewhere (the receipt reader or correction flow should produce valid dates), so we'll let it raise rather than catching it.

5. **The rule card's meal_limit and max_age_days are always present:** `claim_decision.py` loads them, so by the time decide_claim is called, rules["meal_limit"] is a dict and rules["max_age_days"] is an int.
