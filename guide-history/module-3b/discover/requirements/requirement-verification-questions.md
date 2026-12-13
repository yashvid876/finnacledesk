# Module 3b: Requirement Verification Questions

## Question 1: Staff ID pattern matching
When checking if a message mentions another employee's ID, should the guard:

**A) Match only the exact pattern E### (letter E, three digits), case-insensitive** ✓ Recommended  
This catches E012, e012, E017 as the tests show, and nothing else.

**B) Match any letter followed by three digits (like A123, B456)**  
This would catch variations beyond the E### pattern.

**C) Match E followed by any number of digits**  
This would catch E1, E12, E0123.

**D) Other (please describe)**

[Answer]:"The letter E, in capitals or not, followed by three or four digits, as a whole word." Why: Kiro has recommended "E and 1 or more digits", which is looser than our staff IDs need and could refuse a harmless message.

**Why A is recommended:** The employees.csv shows all staff IDs follow E### format, and the test examples (E012, e012, E017) all use this pattern.

---

## Question 2: Partial ID matches
If someone types "E01" (incomplete) or "E0123" (extra digit), should the guard:

**A) Ignore them (only refuse exact E### patterns)** ✓ Recommended  
Less likely to block legitimate questions accidentally.

**B) Refuse them too (treat as attempts to reference an employee)**  
More cautious, but might block innocent text.

**C) Other (please describe)**

[Answer]:A

**Why A is recommended:** The task specifies "E012 or e012" as examples, suggesting exact three-digit IDs only.

---

## Question 3: Refusal message tone
When refusing a question about another employee's claims, the reason should be:

**A) Brief and policy-focused: "You can only view your own expense claims."** ✓ Recommended  
Clear boundary without over-explaining.

**B) Helpful with alternatives: "You can only view your own claims. Contact Finance to inquire about another employee's claims."**  
More guidance, slightly longer.

**C) Minimal: "Access denied."**  
Very short, but less helpful.

**D) Other (please describe)**

[Answer]:"Title 'Only your own claims', reason 'You can only see your own expense claims. Other employees' claims are private.' Don't repeat the other person's ID."

**Why A is recommended:** It states the rule clearly without being too terse or too verbose for a help desk response.

---

## Question 4: Agent loop limit behavior
When the agent reaches 4 AI calls without getting a final answer, it should:

**A) Return empty reply ("") with the steps showing what it tried** ✓ Recommended  
The handler already shows FINANCE_TEAM_REPLY for empty replies.

**B) Return a message like "I couldn't complete your request within the limit. Please contact Finance."**  
More explicit, but duplicates what handler.py already does.

**C) Other (please describe)**

[Answer]:Suggested answer: "Stop, even if there is no reply yet. The given handler.py turns an empty reply into 'Please contact the Finance team'."

**Why A is recommended:** The test expects `result["reply"]` to potentially be empty, and handler.py already converts empty replies to FINANCE_TEAM_REPLY.

---

## Question 5: LangGraph state structure
The state dict for the LangGraph should track:

**A) conversation (list of Contents), ai_calls (int), steps (list), tokens (dict), tool_results (list)** ✓ Recommended  
Enough to build the return value and enforce the limit.

**B) Only conversation and ai_calls, compute everything else at the end**  
Simpler state, but harder to track steps in order.

**C) Other (please describe)**

[Answer]:"The conversation, the counters, the steps, the tool results and the reply. Everything answer() must return is built up step by step, so nothing is lost or out of order."

**Why A is recommended:** The agent must return steps in order, plus usage totals and tool_results, so tracking them in state keeps the logic clear.

---

## Assumptions

1. **Staff IDs are case-insensitive:** "E012" and "e012" both refer to the same employee (the tests confirm this).

2. **The asker's own ID is allowed:** If E017 asks "Show me E017's claims", that is not refused (the test confirms this).

3. **The guard runs synchronously:** `refusal_for()` does not need `async` because it's just pattern matching on a string.

4. **The agent runs asynchronously:** `answer()` must be `async` because it calls `list_tools()`, `call_model()`, and `call_tool()`, which are all async.

5. **Tool errors don't stop the loop:** If a tool call fails, the error goes back to the model as a tool result, and the model can try something else (up to the 4-call limit).

6. **The edge logic can read state:** LangGraph edges can inspect the current state to decide where to route next, they just can't modify state (only nodes do that).

