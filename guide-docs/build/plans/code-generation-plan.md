# Code Generation Plan - Module 1: The Gemini Call

This plan breaks down the implementation into small, verifiable steps. Each checkbox will be ticked as the step is completed.

## Step 1: Create the retry-decorated helper function
- [x] Add an inner function `_call_with_retry(message_text, system_instruction)` inside `call_gemini()`
- [x] Decorate it with `@retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=1, max=4))`
- [x] This helper will contain the actual API call logic and can raise exceptions to trigger retries

**Why:** Separating the retry logic into a decorated helper keeps the code clean and makes it easy to measure total duration in the outer function.

## Step 2: Create the Gemini client and call the API
- [x] Inside `_call_with_retry()`, create the client: `client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))`
- [x] Create the config: `config = types.GenerateContentConfig(system_instruction=system_instruction)`
- [x] Call the API: `response = client.models.generate_content(model=MODEL_NAME, contents=message_text, config=config)`
- [x] Return the response object from the helper

**Why:** This follows the exact API pattern specified in the requirements and task rules.

## Step 3: Extract and return the reply text
- [x] In the outer `call_gemini()`, call the helper and store the response
- [x] Get the reply text: `reply = response.text if hasattr(response, 'text') and response.text else ""`
- [x] This handles the case where Gemini returns no text

**Why:** The docstring says to return "" if there's no text. Using `hasattr` and a conditional ensures we safely handle empty responses.

## Step 4: Extract the token counts from usage_metadata
- [x] Read `response.usage_metadata`
- [x] Create the usage dict: `{"input_tokens": response.usage_metadata.prompt_token_count, "output_tokens": response.usage_metadata.candidates_token_count, "total_tokens": response.usage_metadata.total_token_count}`

**Why:** These are the real token counts from Gemini that LangSmith needs for cost tracking. We read them directly with no calculations.

## Step 5: Measure duration and wrap errors
- [x] At the start of `call_gemini()`, capture `start_time = time.time()`
- [x] Wrap the helper call in a try-except block
- [x] In the except clause, catch any Exception and raise `GeminiAPIError("Failed to reach Gemini after 3 attempts")` from it
- [x] After success, calculate `duration = time.time() - start_time`

**Why:** This measures wall-clock time including all retries and waits. The except clause handles the case where all 3 attempts fail.

## Step 6: Return the complete dict
- [x] Return a dict with three keys: `{"reply": reply, "usage_metadata": usage_metadata, "duration": duration}`

**Why:** This matches the structure that `handler.py` expects and that the tests verify.

## Step 7: Run the unit tests
- [x] Run `uv run pytest tests/test_module1.py`
- [x] Verify all 6 tests pass (1 live test skipped)
- [x] Fix any failures before proceeding

**Why:** The unit tests verify the core behavior with a fake Gemini, so they catch logic errors without needing a real API key.

## Step 8: Test with real Gemini via CLI
- [x] Run `uv run ask.py "What is FinnacleDesk?" --as E012`
- [x] Verify the JSON output has a reply and usage with token counts > 0
- [x] This confirms the function works with the real Gemini API

**Why:** This end-to-end test shows the function integrates correctly with the real service and returns actual token counts.

## Step 9: Run the full check suite
- [x] Run `uv run check.py`
- [x] Verify all 7 checks show PASS
- [x] This includes the chat endpoint test via TestClient

**Why:** `check.py` verifies the entire system works together, including the FastAPI endpoint that the chat page will use.
