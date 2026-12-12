# Requirements - Module 1: The Gemini Call

## Goal
Complete the `call_gemini(message_text, system_instruction)` function in `gemini_client.py` so FinnacleDesk can send questions to Google's Gemini model and get back answers with accurate token counts. This lets the desk track AI costs and retry when Gemini is temporarily overloaded.

## Functional Requirements

### FR1: Send question and system instruction to Gemini
The function must call Gemini's API using the specified method: `genai.Client(api_key=os.getenv("GEMINI_API_KEY"))` to create a client, then `client.models.generate_content()` with the model name, the user's message text, and a config object containing the system instruction.

**Test:** `test_it_sends_the_question_and_the_instruction` verifies the model name, message text, and system instruction reach Gemini correctly.

### FR2: Return the answer text
Extract the text from Gemini's response and return it in a dict with key `reply`. If the response has no text or the text is empty, return an empty string `""`.

**Test:** `test_it_returns_the_answer` checks that the reply field contains Gemini's answer text.

### FR3: Return real token counts from Gemini's metadata
Read the three token counts from the response's `usage_metadata` attribute: `prompt_token_count` (input), `candidates_token_count` (output), and `total_token_count`. Return them in a dict with key `usage_metadata` containing `input_tokens`, `output_tokens`, and `total_tokens`. Never estimate or invent these numbers - LangSmith calculates cost from them.

**Test:** `test_it_returns_the_real_token_counts` verifies all three counts match what Gemini reported.

### FR4: Return call duration including retries
Measure and return the total time the call took, from start to finish, including all retry waits. Return it in seconds as a numeric value (int or float) with key `duration`.

**Test:** `test_it_reports_how_long_the_call_took` checks that duration is a non-negative number.

### FR5: Retry failed calls up to 3 attempts
If the API call raises any exception, retry it. Make at most 3 attempts in all. Wait 1 second before the second attempt and 2 seconds before the third attempt. Use tenacity's `@retry` decorator with `stop_after_attempt(3)` and `wait_exponential(multiplier=1, min=1, max=4)` to handle this.

**Test:** `test_a_failure_is_retried` checks that one failure leads to a successful second attempt.

### FR6: Raise GeminiAPIError after 3 failed attempts
If all 3 attempts fail, raise `GeminiAPIError` with a short message like "Failed to reach Gemini after 3 attempts". The handler will convert this to a friendly user message.

**Test:** `test_it_gives_up_after_three_attempts` verifies exactly 3 attempts are made before raising the error.

## Guardrails (What Must Never Happen)

### G1: Never expose the API key
The key comes from the `.env` file via `os.getenv("GEMINI_API_KEY")`. The function must never print it, log it, or write it to any file. The key check at the Finish stage scans staged files to ensure no key leaked in.

**Enforcement:** Use `os.getenv()` directly in the client constructor with no intermediate variables that might be logged. Never print or log the client object or the key value.

### G2: Never fabricate token counts
LangSmith's cost tracking depends on accurate token counts. The function must read them from Gemini's `usage_metadata` and return them unchanged. Never estimate, guess, or hardcode token values.

**Enforcement:** Read the three fields directly from `response.usage_metadata` and return them in the dict. No calculations or defaults.

### G3: Never modify given code
The `@traceable` decorator, imports, `MODEL_NAME`, `GeminiAPIError` class, and all files except `gemini_client.py` must remain unchanged. The locked test file `tests/test_module1.py` cannot be edited.

**Enforcement:** Only edit the body of `call_gemini()` in `gemini_client.py`. Check the execution plan confirms this before coding.

## Success Criteria (How We Know It Works)

1. **Unit tests pass:** `uv run pytest tests/test_module1.py` shows all 6 tests pass (the 7th, marked `live`, is skipped)
2. **CLI works with real Gemini:** `uv run ask.py "What is FinnacleDesk?" --as E012` prints a JSON response with a reply and usage showing input_tokens, output_tokens, and total_tokens all greater than zero
3. **All checks pass:** `uv run check.py` runs 7 checks and all show PASS, confirming the chat endpoint works end-to-end

These three outputs will be quoted in the Code and test run stage to prove completion.
