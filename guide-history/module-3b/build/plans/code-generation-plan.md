# Module 3b: Code Generation Plan

## Step 1: Implement `guard.refusal_for()` in `guard.py`
- [x] Import `re` for regex matching
- [x] Define the pattern `r'\bE\d{3,4}\b'` to match staff IDs (E followed by 3 or 4 digits, as a whole word)
- [x] Find all matches in the text, case-insensitive
- [x] Convert all matches to uppercase for comparison
- [x] Convert asker_id to uppercase for comparison
- [x] If any match is not equal to asker_id, return the refusal dict with title "Only your own claims" and reason about privacy
- [x] Otherwise return None

## Step 2: Import required modules in `agent.py`
- [x] Import `time` for timing tool calls
- [x] Import `TypedDict` from `typing` for state type annotation
- [x] Import `StateGraph` and `END` from `langgraph.graph`
- [x] Import `Content` and `Part` from `google.genai.types`
- [x] Import the helpers from `model_tools`: `list_tools`, `call_model`, `call_tool`, `tool_reply`, `ai_step`, `tool_step`

## Step 3: Define the state TypedDict in `agent.py`
- [x] Create `AgentState` as a TypedDict with fields: `conversation` (list), `ai_calls` (int), `steps` (list), `input_tokens` (int), `output_tokens` (int), `total_tokens` (int), `tool_results` (list), `reply` (str)

## Step 4: Implement the `model_step` node in `agent.py`
- [x] Define async function `model_step(state)` that takes the current state
- [x] Get the list of available tools with `await list_tools(session)` (session needs to be accessible)
- [x] Call the model with `await call_model(state["conversation"], tools)`
- [x] Increment `state["ai_calls"]` by 1
- [x] Append the model's Content to `state["conversation"]`
- [x] Add the model's token counts to the running totals
- [x] Create an ai_step and append to `state["steps"]`
- [x] If the model returned text (not just tool calls), save it to `state["reply"]`
- [x] Return the updated state

## Step 5: Implement the `tool_step` node in `agent.py`
- [x] Define async function `tool_step(state)` that takes the current state
- [x] Get the last message in the conversation (the model's latest reply)
- [x] Extract the tool_calls from that message's parts
- [x] For each tool call: record start time, call the tool with `await call_tool(session, call.name, call.args, asker_id)`, record end time, catch any exception
- [x] For each result: append to `state["tool_results"]` as `{"name": tool_name, "data": result_or_error}`
- [x] For each result: create a tool_step with timing and append to `state["steps"]`
- [x] Build the list of (call, result) tuples
- [x] Create the tool reply message with `tool_reply(calls_and_results)` and append to `state["conversation"]`
- [x] Return the updated state

## Step 6: Implement the routing edge logic in `agent.py`
- [x] Define function `should_continue(state)` that checks the last message in the conversation
- [x] If the last message is from the model and has tool_calls, and `state["ai_calls"] < MAX_AI_CALLS`, return "tools"
- [x] Otherwise return "end"

## Step 7: Build and compile the StateGraph in `agent.py`
- [x] Modify `answer()` to be async and take `session`, `text`, `asker_id`
- [x] Create the initial state: conversation starts with user's message, all counters at 0, empty lists
- [x] Store `session` and `asker_id` in a way the nodes can access (closure or pass as part of state)
- [x] Create the StateGraph with AgentState
- [x] Add the `model_step` node
- [x] Add the `tool_step` node
- [x] Set `model_step` as the entry point
- [x] Add conditional edge from `model_step`: if "tools" go to `tool_step`, if "end" go to END
- [x] Add edge from `tool_step` back to `model_step`
- [x] Compile the graph
- [x] Invoke the graph with the initial state
- [x] Return the final state as a plain dict with the required keys

## Step 8: Test the implementation
- [x] Run `uv run pytest tests/test_module3b.py` and verify all tests pass
- [x] Run the three manual ask.py commands and verify correct behavior
- [x] Run `uv run check.py` and verify all checks pass
