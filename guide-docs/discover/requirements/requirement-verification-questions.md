# Requirements Verification Questions - Module 1

## Question 1: Empty response handling
When Gemini returns a response but the text is empty or None, what should `call_gemini()` return?

**A.** Return an empty string "" for the reply field (recommended)  
**B.** Return a default message like "No response"  
**C.** Raise GeminiAPIError  
**D.** Other (please describe)

**Why A:** The docstring says to return "" if there is no text. This keeps the function simple and lets the handler decide what to tell the user.

[Answer]:"Return the empty string as it is"

---

## Question 2: Retry behavior scope
Which errors should trigger a retry?

**A.** Any exception from generate_content() (recommended)  
**B.** Only network errors (connection, timeout)  
**C.** Only specific Gemini errors (503, rate limit)  
**D.** Other (please describe)

**Why A:** The tests show a RuntimeError("503 The model is overloaded") being retried. Since we don't know all possible Gemini error types, retrying any exception is safer for reliability.

[Answer]:"Any error from the call. Make at most 3 attempts in all, waiting 1 second and then 2 seconds between them."

---

## Question 3: Duration measurement
Should the duration field include retry wait times?

**A.** Yes, include all wait time between retries (recommended)  
**B.** No, only the actual API call time  
**C.** Other (please describe)

**Why A:** The docstring says "including any retries." This shows the user the real end-to-end time they waited.

[Answer]:"Yes: the total time, including the retries and waits, as the docstring says."

---

## Question 4: GeminiAPIError message content
When all 3 attempts fail, what should the error message say?

**A.** A short generic message like "Gemini API unavailable after 3 attempts" (recommended)  
**B.** Include the last exception's message  
**C.** Just "API Error"  
**D.** Other (please describe)

**Why A:** The rule says "raise GeminiAPIError with a short message." This tells the developer what happened without exposing internal details to logs.

[Answer]:"A short message such as 'Failed to reach Gemini after 3 attempts'; handler.py turns it into the friendly reply. Nothing logs the key or the settings."

---

## Assumptions

1. The API key is already set in `.env` and is valid - we don't validate it in this function
2. The `MODEL_NAME` constant is correct and doesn't need to be changed
3. The `@traceable` decorator works as-is and doesn't need configuration
4. The response from `generate_content()` always has a `usage_metadata` attribute with the three token count fields when it succeeds
5. Tenacity's retry decorator will be applied to a helper function that makes the actual call, since decorators are cleaner than manual retry loops
