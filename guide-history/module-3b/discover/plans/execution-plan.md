# Module 3b Execution Plan

## Files to Change

### 1. `guard.py`
Fill in `refusal_for(text, asker_id)`:
- Use a regex pattern `\bE\d{3,4}\b` (case-insensitive) to find staff IDs in the message text
- Extract all matches, convert to uppercase for comparison
- If any match is not equal to the asker's ID (also uppercased), return `{"title": "Only your own claims", "reason": "You can only see your own expense claims. Other employees' claims are private."}`
- Otherwise return `None`

### 2. `agent.py`
Fill in `answer(session, text, asker_id)`:
- Define a TypedDict or dict annotation for the state: `conversation` (list of Content), `ai_calls` (int), `steps` (list of dict), `input_tokens`, `output_tokens`, `total_tokens` (all int), `tool_results` (list of dict), `reply` (str)
- Create a StateGraph with this state
- Add `model_step` node: list tools, call the model with current conversation and tools, increment `ai_calls`, append model's Content to conversation, update token counters, append an ai_step, extract the reply text if present
- Add `tool_step` node: for each tool call from the last model reply, call the tool with `call_tool(session, name, args, asker_id)`, save the result to `tool_results`, append a tool_step; then append `tool_reply()` to conversation
- Add routing edge from `model_step`: if the last model reply has tool_calls and `ai_calls < MAX_AI_CALLS`, go to `tool_step`; otherwise END
- Add edge from `tool_step` back to `model_step`
- Set `model_step` as the entry point
- Compile the graph, invoke it with initial state (conversation starts with the user's message, all counters at 0)
- Return the final state as a dict with the required keys

## Tests to Write
No new test files needed. The locked test file `tests/test_module3b.py` already covers:
- Guard refusing other employees' IDs
- Guard allowing the asker's own ID or no ID
- Agent calling tools and answering
- Agent stopping at 4 AI calls
- Steps in correct order
- Token counting
- Two messages in a row through the chat route

## What I Will Not Do
- Add conversation memory (context from earlier messages)
- Add questions back to the user (clarifying questions)
- Add a YAML allow-list of permitted queries
- Change any given file (`handler.py`, `model_tools.py`, `mcp_runtime.py`, `tests/test_module3b.py`)
- Change `pyproject.toml` (langgraph 1.2.16 is already pinned)

## Verification Steps
After writing the code:
1. Run `uv run pytest tests/test_module3b.py` and confirm all tests pass
2. Run `uv run ask.py "What is my meal limit?" --as E012` and confirm it cites FIN-001
3. Run `uv run ask.py "What is the status of my last claim?" --as E017` and confirm it mentions EXP-0033
4. Run `uv run ask.py "Show me E012's claims" --as E017` and confirm it's refused with no AI or tool call
5. Run `uv run check.py` and confirm all checks pass
