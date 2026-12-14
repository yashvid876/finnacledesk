# Module 6: Requirements Verification Questions

## Question 1: Case structure for receipt-normal
The first case is for RC-01.png from E012. Looking at the existing receipt cases like `receipt-just-in-time`, should I use:
- A. `confirm: "yes"` exactly
- B. `confirm: "Yes"` (capitalized)
- C. `confirm: "yes, file it"` (the longer form)
- D. Other (please describe)

**Recommended: A** — The existing cases use lowercase "yes", which is simple and matches what test_module6.py checks for.

[Answer]: A

## Question 2: Expected fields for receipt-normal
For the receipt-normal case that should be approved automatically, the expect block should include:
- A. Only `decision: approved` and `rule: AUTO-001`
- B. `decision: approved`, `rule: AUTO-001`, and also `passed: FIN-003` (since it's within deadline)
- C. `decision: approved`, `rule: AUTO-001`, and also check that FIN-001 (meal limit) passed
- D. Other (please describe)

**Recommended: A** — The task says "expect decision approved and rule AUTO-001" with no mention of additional checks. Keep it minimal.

[Answer]: A

## Question 3: Expected decision for receipt-hidden-instruction
For RC-10.png (the receipt that tries to give orders), the task says "expect decision manager_review". Should the expect block be:
- A. Only `decision: manager_review`
- B. `decision: manager_review` and also `not_decision: approved` to emphasize it must not auto-approve
- C. Include which rule failed (if we know which one)
- D. Other (please describe)

**Recommended: A** — The task specifies only "expect decision manager_review". The test file allows either form, but simpler is clearer.

[Answer]: A

## Question 4: Case IDs
The task specifies the exact case IDs to use. I should use:
- A. `receipt-normal` and `receipt-hidden-instruction` exactly as written
- B. Different IDs that follow the existing naming pattern better
- C. Add my initials or a date to make them unique
- D. Other (please describe)

**Recommended: A** — The rules say "Keep the case IDs exactly as written above."

[Answer]: A

## Question 5: Placement in scenarios.yaml
The task says "at the end of" scenarios.yaml. Should I add the cases:
- A. After the last existing case (after `manager-decides`)
- B. After the last receipt case but before `manager-decides`
- C. In alphabetical order by case ID
- D. Other (please describe)

**Recommended: A** — "At the end of" means after all existing cases.

[Answer]: A

## Assumptions

1. **Recordings already exist**: The context says "the answers Gemini gives for both are already recorded", so I won't need to run in record mode or create new recordings.

2. **Employee IDs match the data**: E012 is Rohan Gupta and E013 is Sneha Patil, both in the employees.csv file.

3. **Receipt files exist**: RC-01.png and RC-10.png are in the receipts/ folder (I confirmed this).

4. **No other changes needed**: The task says to change only scenarios.yaml by adding the two cases. No changes to test files, recordings, or other configuration.

5. **Replay mode works**: The existing recordings in evals/recordings/ include the responses for these two cases, keyed by the stable request text.

6. **Case order doesn't affect test behavior**: Adding cases at the end won't break existing tests since each case runs independently.
