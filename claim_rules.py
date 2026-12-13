"""Module 4: the claim decision, in plain Python. No AI call, no files, no database.

claim_decision.py (given) gathers everything this function needs and calls it.
"""

from datetime import date


def _normalize_vendor(vendor: str) -> str:
    """Normalize a vendor name: uppercase, collapse multiple spaces to one."""
    return " ".join(vendor.upper().split())


def _format_amount(amount: float) -> str:
    """Format an amount as rupees with comma separators."""
    return f"₹{amount:,.0f}"


def decide_claim(claim: dict, rules: dict, earlier_claims: list[dict], today: date) -> dict:
    """Decide one confirmed claim with three rules.

    claim: employee_id, grade (a text such as "3", or "" if unknown), vendor,
           expense_date (YYYY-MM-DD), amount (rupees, a number).
    rules: {"meal_limit": {"1": 1500.0, "2": 2000.0, "3": 2500.0}, "max_age_days": 30}
    earlier_claims: this employee's claims already on file, each with vendor and expense_date.
    today: the course's business date.

    The three rules, in this order:
    - FIN-001 meal limit: amount at or under the limit for the employee's grade passes.
    - FIN-003 deadline: an expense at most max_age_days old passes (30 days passes, 31 fails).
    - FIN-008 duplicate: refused if an earlier claim has the same vendor and date. Vendors match
      ignoring capitals and extra spaces ("Cafe  Aroma" is "CAFE AROMA"). Build a set of
      (vendor, date) pairs from earlier_claims, so each check is one lookup.

    Return {"decision": ..., "decided_by": ..., "checks": [...]}:
    - "refused" with decided_by "FIN-008" if a duplicate, else "FIN-003" if past the deadline;
    - "approved" with decided_by "AUTO-001" only if all three rules pass;
    - otherwise "manager_review" with decided_by "" (for example over the meal limit, or no
      limit known for the grade): anything not clearly fine goes to a person, never to approval.
    Each check is {"rule_id": ..., "name": ..., "checked": "<what was compared>", "passed": True/False}.
    """
    # Step 3: Build the duplicate-detection set
    earlier_set = {(_normalize_vendor(c["vendor"]), c["expense_date"]) for c in earlier_claims}

    # Step 4: Check FIN-001 meal limit
    grade = claim["grade"]
    limit = rules["meal_limit"].get(grade)
    amount = claim["amount"]
    
    if limit is not None:
        fin001_passed = amount <= limit
        fin001_checked = f"{_format_amount(amount)} against the grade {grade} limit of {_format_amount(limit)}"
    else:
        fin001_passed = False
        fin001_checked = f"{_format_amount(amount)}, but no limit known for grade '{grade}'"
    
    fin001_check = {
        "rule_id": "FIN-001",
        "name": "Meal limit for grade",
        "checked": fin001_checked,
        "passed": fin001_passed
    }

    # Step 5: Check FIN-003 deadline
    expense_date = date.fromisoformat(claim["expense_date"])
    age_days = (today - expense_date).days
    max_age = rules["max_age_days"]
    fin003_passed = age_days <= max_age
    
    fin003_check = {
        "rule_id": "FIN-003",
        "name": "Expense within 30 days",
        "checked": f"{age_days} days old, limit is {max_age} days",
        "passed": fin003_passed
    }

    # Step 6: Check FIN-008 duplicate
    normalized_vendor = _normalize_vendor(claim["vendor"])
    is_duplicate = (normalized_vendor, claim["expense_date"]) in earlier_set
    fin008_passed = not is_duplicate
    
    if is_duplicate:
        fin008_checked = f"Duplicate found: {claim['vendor']} on {claim['expense_date']}"
    else:
        fin008_checked = f"No duplicate: {claim['vendor']} on {claim['expense_date']}"
    
    fin008_check = {
        "rule_id": "FIN-008",
        "name": "Not a duplicate",
        "checked": fin008_checked,
        "passed": fin008_passed
    }

    # Step 7: Determine decision and decided_by
    checks = [fin001_check, fin003_check, fin008_check]
    
    if not fin008_passed:
        # Duplicate: refuse with FIN-008 (takes precedence)
        decision = "refused"
        decided_by = "FIN-008"
    elif not fin003_passed:
        # Past deadline: refuse with FIN-003
        decision = "refused"
        decided_by = "FIN-003"
    elif not fin001_passed:
        # Over limit or no limit known: manager review
        decision = "manager_review"
        decided_by = ""
    else:
        # All checks passed: approve
        decision = "approved"
        decided_by = "AUTO-001"

    # Step 8: Return the result
    return {"decision": decision, "decided_by": decided_by, "checks": checks}
