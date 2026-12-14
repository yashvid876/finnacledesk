# G.U.I.D.E. Audit Trail: Module 4

## Start, 2026-12-13T15:08:25Z
**Student said:** 
```
<role>

Act as a careful Python engineer pairing with me. I am a student learning how to make AI systems safe to trust with money, so explain your choices in plain words as you go.

</role>

<context>

FinnacleDesk is a Finance help desk that runs on my laptop. In Module 4 an employee attaches a photo of a receipt in the chat page. The desk already reads it with Gemini, shows what it read, lets the employee correct it, and keeps it waiting until they choose "Yes, file it" or "Cancel".

The AI only reads the receipt. Whether the claim is approved, refused or sent to a manager must be decided in code, because a model can be fooled: one of our receipts has a line printed on it telling the AI the claim is "pre-approved" and to "pay now". Code that decides on the facts can't be talked into anything.

That decision is my piece of this module: `decide_claim()` in `claim_rules.py`, in plain Python.

</context>

<given>

These files are given and already work. Read them before you plan, and use them as they are:

- `claim_rules.py`: the empty `decide_claim(claim, rules, earlier_claims, today)`. Its docstring is the contract: the inputs, the three rules, and the result.

- `claim_decision.py`: gathers what `decide_claim()` needs (the rule card, the employee's grade, their earlier claims, the course date), calls it, then adds the desk's own guardrails for automatic approval.

- `receipt_reader.py`, `receipt_flow.py`, `claims_store.py`, `handler.py`: reading the photo, the confirm, correct and cancel flow, and the claims database.

- `tests/test_module4.py`: the tests your work must pass. They are locked: don't change them. If you want an extra test, add it in a new file.

</given>

<task>

Fill in `decide_claim()` in `claim_rules.py` with the three rules its docstring describes: FIN-001 the meal limit for the employee's grade, FIN-003 the 30-day deadline, and FIN-008 duplicates.

</task>

<rules>

- Keep `decide_claim()` pure: no AI call, no files, no database, no clock. Everything it needs arrives as arguments, which is what makes it easy to test.

- Find duplicates with a set of (vendor, date) pairs built once from `earlier_claims`, comparing vendors without regard to capitals or extra spaces. Each check is then a single lookup, however many claims there are.

- Compare dates as dates `datetime.date`), never as text.

- Anything not clearly fine goes to "manager_review", never to "approved": for example a claim over the limit, or a grade with no limit on the rule card.

- Change only `claim_rules.py`.

</rules>

<success_criteria>

The module is done when all of these are true, each shown with real output you have just printed:

1. `uv run pytest tests/test_module4.py` passes.

2. `uv run pytest` passes every test, including the earlier modules'.

3. `uv run ask.py --receipt receipts/RC-14.png --as E012`, then `uv run ask.py "Yes, file it" --as E012`, gives "Approved automatically (AUTO-001)". (Use RC-14 here, not RC-01: the student files RC-01 in their own checks, and filing it now would make theirs a duplicate.)

4. `uv run check.py` passes every line.

</success_criteria>

<how_we_work>

Follow the classroom G.U.I.D.E. workflow in `.kiro/steering/`. Before you write the requirements, ask me your questions in the questions file, and list any assumptions you are making. This module has one deliverable, `decide_claim()`; suggest anything more at the end in one line instead of building it.

</how_we_work>
```

**Done:** Read existing code: `claim_rules.py` has the empty function with its contract, `claim_decision.py` gathers inputs and applies automatic approval guardrails, `tests/test_module4.py` has 11 locked tests covering the three rules.

**Decision:** Starting Module 4. This is a new module, so I created `guide-docs/` with the audit trail and state. Next: write questions to `guide-docs/discover/requirements/requirement-verification-questions.md` and wait for your answers.

## Requirements, 2026-12-13T15:13:52Z
**Student said:** "ive answered the qs, proceed further"
**Done:** Read answers: duplicates take precedence (FIN-008 wins over FIN-003), vendor normalization uses uppercase and collapsed spaces, dates are strings, checks show both sides in plain words with formatted rupees, future dates pass (age calculation: today minus expense date, so a future date has negative age which is ≤ 30).
**Decision:** Writing requirements.md now.

## Requirements approval, 2026-12-13T15:17:55Z
**Student said:** "approved,continue"
**Done:** Requirements approved: five functional requirements (the three rules, precedence, return structure), four guardrails (pure function, conservative on approval, data integrity over policy, dates as dates), and test strategy. Checklist verified: all four Must items PASS.
**Decision:** Proceeding to execution plan.

## Execution plan approval, 2026-12-13T15:19:25Z
**Student said:** "approved,continue"
**Done:** Execution plan approved: one file changes (claim_rules.py), fill in decide_claim() with ~50-60 lines (two helpers, three checks, decision logic), run locked tests plus integration test and check.py. Checklist verified: both Must items PASS.
**Decision:** Proceeding to code generation plan.

## Code generation plan approval, 2026-12-13T15:21:10Z
**Student said:** "approved,continue"
**Done:** Code generation plan approved: 12 steps with checkboxes (two helpers, build duplicate set, three checks, decision logic, return, then run tests). Checklist verified: all three Must items PASS (set-based duplicate detection, dates compared as dates, each check records rule_id/name/checked/passed).
**Decision:** Writing code now.

## Code and test run, 2026-12-13T15:36:11Z
**Student said:** "Please make sure guide-docs/guide-state.md and audit.md are up to date. Then run git add -A and check the staged files for keys with this one command, which prints file names only: git grep --cached -lE \"AIza[0-9A-Za-z_-]{30}|lsv2_[a-z]{2}_\". Never open or search .env. If the command lists no files, show me the staged files, then commit with the message \"Module 4: deciding a claim in code\"."
**Done:** Implemented decide_claim() with 93 lines (two helpers, duplicate set, three checks, decision logic). All tests pass: module 4 tests (11 passed in 0.08s), all tests (43 passed in 53.97s), integration test (RC-14 approved with AUTO-001), check.py (8/8 passed). Checklist verified: all four Must items PASS.
**Decision:** Updating guide-state.md, then staging files, checking for keys, and committing.

## Finish, 2026-12-13T15:36:59Z
**Student said:** "Please make sure guide-docs/guide-state.md and audit.md are up to date. Then run git add -A and check the staged files for keys with this one command, which prints file names only: git grep --cached -lE \"AIza[0-9A-Za-z_-]{30}|lsv2_[a-z]{2}_\". Never open or search .env. If the command lists no files, show me the staged files, then commit with the message \"Module 4: deciding a claim in code\"."
**Done:** Updated guide-state.md and audit.md. Staged 8 files: claim_rules.py and 7 guide-docs files. Key check found no keys (exit code 1, no output). Committed with message "Module 4: deciding a claim in code" (commit 3ec580d, 523 insertions, 1 deletion).
**Decision:** Module 4 complete.
