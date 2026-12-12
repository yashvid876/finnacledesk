# Execution Plan - Module 1: The Gemini Call

## Files to Change

### 1. `gemini_client.py` (modify)
Fill in the body of the `call_gemini(message_text, system_instruction)` function. This is the only application code file that changes in this module.

**What will be added:**
- A helper function decorated with `@retry` from tenacity to handle the retries
- Code to create the Gemini client with the API key from environment
- Code to call `generate_content()` with the model, message, and system instruction
- Code to extract the reply text (or "" if empty)
- Code to read the three token counts from `usage_metadata`
- Code to measure total duration including retries
- Code to return a dict with `reply`, `usage_metadata`, and `duration`
- Exception handling to raise `GeminiAPIError` after retries are exhausted

**What stays unchanged:**
- All imports at the top
- The `MODEL_NAME` constant
- The `GeminiAPIError` class definition
- The `@traceable` decorator line above `call_gemini()`
- The function signature of `call_gemini()`

## Tests to Write

No new test files. The locked test file `tests/test_module1.py` already has 6 unit tests plus 1 live test. These cover:
- Returning the answer text
- Returning real token counts
- Sending the question and system instruction correctly
- Reporting call duration
- Retrying on failure
- Giving up after 3 attempts

## Tests to Run

1. **Unit tests:** `uv run pytest tests/test_module1.py` - should show 6 passed, 1 skipped
2. **CLI test:** `uv run ask.py "What is FinnacleDesk?" --as E012` - should print JSON with a reply and usage showing real token counts > 0
3. **Full check:** `uv run check.py` - should show all 7 checks PASS
4. **Chat endpoint test:** `POST http://127.0.0.1:8000/api/chat` with a test message - should return reply, steps, and usage (this is part of check.py)

## What We Will Not Do

- Not changing `handler.py`, `main.py`, `ask.py`, `check.py`, or any files in `ui/`
- Not modifying the locked test file `tests/test_module1.py`
- Not adding new dependencies to `pyproject.toml` (tenacity, google-genai, and langsmith are already there)
- Not creating additional test files (the provided tests are sufficient)
- Not adding logging of the API key or token details beyond what LangSmith's `@traceable` already does
- Not implementing conversation history (that's Module 3)
- Not implementing image handling (the handler already rejects images)

## Implementation Approach

The function will use a **two-part structure**:

1. **Inner helper function** with the `@retry` decorator that makes the actual API call and can raise exceptions
2. **Outer timing wrapper** in `call_gemini()` itself that measures duration and formats the return dict

This keeps the retry logic clean and makes it easy to measure total time including all retries and waits.
