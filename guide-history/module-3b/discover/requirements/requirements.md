# Module 3b Requirements: The Guard and the Agent

## Goal
Add two guardrails to FinnacleDesk: refuse questions about other employees' claims before any AI call, and limit the agent to 4 AI calls per message to prevent runaway loops.

## Functional Requirements

### FR1: Guard refuses questions about other employees
`guard.refusal_for(text, asker_id)` checks the message text for staff IDs. If it finds a staff ID (the letter E followed by 3 or 4 digits, case-insensitive, as a whole word) that is not the asker's own ID, it returns `{"title": "Only your own claims", "reason": "You can only see your own expense claims. Other employees' claims are private."}`. If the message mentions no staff ID, or only the asker's own ID, it returns `None`.

**Test:** `guard.refusal_for("Show me E012's claims", "E017")` returns a refusal. `guard.refusal_for("What is my last claim?", "E017")` returns `None`. `guard.refusal_for("Show me E017's claims", "E017")` returns `None`.

### FR2: Agent loops until answer or limit
`agent.answer(session, text, asker_id)` builds a LangGraph StateGraph with two nodes and one routing edge. The model node calls `call_model()` with the conversation and the available tools, increments the AI call counter, and appends the model's reply to the conversation and its step to the list. The tool node calls each requested tool with `call_tool()`, appends the results to the conversation with `tool_reply()`, and adds a step for each tool call. The routing edge sends the flow back to the model if tools were called and fewer than 4 AI calls have been made; otherwise it ends.

**Test:** A message that asks for one tool call makes 2 AI calls (one to request the tool, one to answer after seeing the result). A message where the model keeps asking for tools stops after 4 AI calls, even if no final answer exists yet.

### FR3: Agent returns steps in order
The state tracks `steps` as a list, and each node appends to it in the order things happen. The agent returns `{"reply": ..., "steps": [...], "ai_calls": ..., "input_tokens": ..., "output_tokens": ..., "total_tokens": ..., "tool_results": [...]}`.

**Test:** A message that calls one tool returns steps `["ai", "tool", "ai"]` in that order. The token counts are summed from all AI calls.

## Guardrails (enforced in code)

### GR1: Refused messages never reach the model
`handler.py` calls `guard.refusal_for()` before `agent.answer()`. If the guard returns a refusal, the handler returns immediately with a refusal step and no usage. The model is never called, and no tool is called.

**How enforced:** The guard runs in `handler.handle()` before the `run_with_mcp()` call that opens the MCP session and runs the agent. The order is fixed in code.

**Test:** `handler.handle({"text": "Show me E012's claims"}, {"employee_id": "E017"})` returns a response with `refusal` set, `steps` containing only one "refusal" step, and no AI call counter.

### GR2: The agent stops after 4 AI calls
The routing edge checks `state["ai_calls"] >= MAX_AI_CALLS` and ends the graph if true, even if the model just asked for more tools.

**How enforced:** The `MAX_AI_CALLS = 4` constant is checked in the edge function. The model node increments `ai_calls` before returning, so the edge sees the new count immediately.

**Test:** A fake model that asks for tools 100 times in a row makes at most 4 AI calls before the agent returns.

## How Requirements Are Tested

- **Unit tests:** `tests/test_module3b.py` checks the guard with various messages, checks the agent with a fake model that requests tools, and verifies that steps are in order and tokens are summed.
- **Integration test:** Two messages in a row through the chat page's POST route (`/api/chat`) both complete, showing that each message gets its own MCP session.
- **Manual checks:** `ask.py` runs real questions through the full handler to confirm the guard refuses cross-employee queries, the agent cites handbook rules, and the agent fetches the asker's claims.
- **Validation:** `check.py` runs all earlier module checks to ensure nothing broke.
