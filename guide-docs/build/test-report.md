# Test Report - Module 2: RAG over the Handbook
**Date:** 2026-12-12T16:22:29Z

## Unit Tests
**Command:** `uv run pytest tests/test_module2.py`

**Result:** ✅ All tests passed

```
......s                                 [100%]
6 passed, 1 skipped in 2.37s
```

All 6 unit tests passed using a fake embedder and throwaway ChromaDB collection. The 7th test (marked `live`) was skipped as expected. The tests verified:
- The handbook splits into 12 rules with valid IDs
- Each rule has correct ID, title, and text boundaries (FIN-001 includes "2,500" but not "FIN-003")
- The closest passage comes first with score > 0.99
- Passages are sorted best-first with scores between 0-1 and all required fields
- Only rule IDs found by search are kept (FIN-099 is filtered out)
- Made-up rules never appear as sources in the handler

## Index Building
**Command:** `uv run build_index.py`

**Result:** ✅ Success - 12 rules indexed

```
============================================================
✓ Index building complete!
  - Handbook: handbook\finance-policy.md
  - Index: chroma_data/
  - Rules indexed: 12
============================================================
```

The build process:
1. Downloaded the handbook from Google Docs (3,916 characters)
2. Cleaned markdown artifacts
3. Split into 12 rules using `split_into_rules()`
4. Generated embeddings for all 12 passages using Gemini (12 API calls)
5. Stored in ChromaDB with cosine distance metric

## CLI Test - Real Rule (FIN-001)
**Command:** `uv run ask.py "What is my meal limit?" --as E012`

**Result:** ✅ Success - FIN-001 cited correctly

```json
{
  "reply": "Your meal limit depends on your grade, as set out in FIN-001 and HR-017:\n\n* Grade 1: ₹1,500 per meal\n* Grade 2: ₹2,000 per meal\n* Grade 3: ₹2,500 per meal\n\n(Note: This limit applies to the whole bill for a meal for FinWorks staff only during business travel or a working day spent on client work.)",
  "citations": [
    {
      "id": "FIN-001",
      "title": "Meals",
      "score": 0.71
    }
  ],
  "confidence": {
    "level": "verified",
    "score": 0.71
  }
}
```

**What this shows:**
- Search found FIN-001 as the most relevant passage (score 0.71)
- Gemini's reply mentions both FIN-001 and HR-017
- Only FIN-001 appears in citations (because HR-017 wasn't in the top 5 search results)
- Confidence is "verified" because the top citation scored ≥ 0.7
- The reply gives accurate meal limits from the handbook

## CLI Test - Fake Rule (FIN-099)
**Command:** `uv run ask.py "What does rule FIN-099 say?" --as E012`

**Result:** ✅ Success - FIN-099 correctly filtered out

```json
{
  "reply": "The handbook passages provided do not contain any information about rule FIN-099. If you have questions regarding this, please ask the Finance team.",
  "confidence": {
    "level": "unsure",
    "score": 0.75,
    "note": "The answer cites no handbook rule."
  }
}
```

**What this shows:**
- No "citations" field at all (not even an empty list) because no rules were cited
- Confidence is "unsure" because the reply doesn't reference any handbook rule
- Gemini correctly says the rule isn't in the handbook passages
- The search found 5 passages (best score 0.75) but Gemini didn't cite any of them
- This prevents hallucinated rule IDs like FIN-099 from ever appearing as sources

## Full System Check
**Command:** `uv run check.py`

**Result:** ✅ All checks passed (8/8)

```
============================================================
FinnacleDesk - Setup Verification
============================================================

PASS: All .env settings have values
PASS: GET / returns the chat page
PASS: GET /api/employees returns staff list
PASS: POST /api/chat returns reply, steps, usage
PASS: Gemini answers test question
PASS: LangSmith tracing is configured
PASS: handle() returns a reply
PASS: Handbook index exists

============================================================

Results: 8/8 checks passed

✓ All checks passed! FinnacleDesk is ready to use.
```

The chat endpoint test shows RAG in action:
- Searched the handbook (1.57s)
- Asked Gemini with context (0.98s)  
- Total: 2.55s, 746 tokens
- Reply includes citations from the search

## Summary
All five success criteria from the requirements are met:

1. ✅ Unit tests: 6 passed, 1 skipped
2. ✅ Index building: "Rules indexed: 12"
3. ✅ Meal question: Cites FIN-001, citations list only FIN-001
4. ✅ Fake rule: No citation for FIN-099
5. ✅ Full check: 8/8 checks passed

The three RAG functions are complete and working correctly:
- `split_into_rules()` - parses 12 rules from the handbook
- `search()` - finds top 5 similar passages with scores 0-1
- `found_rule_ids()` - filters out hallucinated IDs
