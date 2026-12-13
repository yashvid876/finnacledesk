# Requirements - Module 2: RAG over the Handbook

## Goal
Implement Retrieval-Augmented Generation (RAG) so FinnacleDesk answers Finance questions from the company handbook instead of from Gemini's memory. This lets the finance team verify every answer against the actual rules, and ensures sources are real rules the search found, not hallucinated rule IDs.

## What is RAG?

**Retrieval-Augmented Generation** combines search and AI:
1. **Index the knowledge** - split the handbook into passages (one per rule), turn each into a vector (embedding), and store in a database (ChromaDB)
2. **Search at query time** - turn the question into a vector the same way, find the most similar passages by cosine distance
3. **Give context to the AI** - pass those passages to Gemini along with the question, so it answers from the handbook instead of its training data
4. **Show sources** - display which rules were used, so the team can check the answer

This is more accurate than relying on Gemini's memory, which may be outdated or wrong about company-specific rules.

## Functional Requirements

### FR1: Parse the handbook into 12 rule passages
`split_into_rules(text)` in `build_index.py` must find each rule by matching the pattern `### **RULE-ID Title**` (like `### **FIN-001 Meals**`), extract its ID, title, and text, and return a list of dicts. A rule's text runs from the end of its heading to the start of the next rule heading (or end of document for the last rule).

**Why:** Each rule becomes one searchable passage. If we don't split correctly, search will mix content from different rules or miss rules entirely.

**Test:** `test_the_handbook_splits_into_its_12_rules` checks that 12 rules come back with valid IDs. `test_each_rule_has_its_id_title_and_text` checks FIN-001 includes "2,500" (its meal limit) but not "FIN-003" (the next rule).

**Returns:** List of dicts, each with:
- `rule_id` - the ID like "FIN-001"
- `title` - the title like "Meals"
- `text` - the rule's paragraph(s), from heading to next heading, whitespace trimmed
- `full_content` - `f"{rule_id} {title}\n\n{text}"` (what gets embedded and searched)

### FR2: Search returns the TOP_K most similar passages
`search(question)` in `handbook_search.py` must embed the question using `embed_question()`, query the ChromaDB collection using `open_collection()`, and return the top 5 (TOP_K) passages, ordered by similarity (best match first).

**Why:** The search finds which rules are relevant to the question by comparing vector similarity. The best matches go to Gemini as context.

**Test:** `test_the_closest_rule_comes_first` checks that when the fake embedder points at FIN-003, that rule comes first. `test_passages_are_best_first_with_all_their_fields` checks the list is sorted by score descending.

**Returns:** List of dicts, each with:
- `rule_id`, `title`, `text`, `source` - from the passage's metadata
- `score` - float from 0 to 1, calculated as `1 - cosine_distance`, clamped between 0 and 1

### FR3: Calculate similarity scores between 0 and 1
The score for each passage must be `1 - cosine_distance` from ChromaDB, clamped to stay between 0 and 1 using `max(0, min(1, 1 - distance))`.

**Why:** A score of 1 means perfect match (same direction in vector space), 0 means opposite. Clamping handles edge cases where distance might be slightly outside 0-2 due to floating point precision.

**Test:** `test_the_closest_rule_comes_first` checks that a near-perfect match has score > 0.99.

### FR4: Return only rule IDs that the search found
`found_rule_ids(reply, passages)` in `handbook_search.py` must extract rule IDs from the reply text (using the RULE_ID regex pattern), keep only IDs that appear in the passages list, and return them in the order the reply first mentions them (no duplicates).

**Why:** Gemini sometimes hallucinates rule IDs like FIN-099 that don't exist. The finance team can only trust sources that the search actually found.

**Test:** `test_only_rule_ids_the_search_found_are_kept` checks that when passages contain FIN-001 and FIN-003, but the reply mentions FIN-099, FIN-001, and FIN-001 again, only ["FIN-001"] comes back. `test_a_made_up_rule_is_never_shown_as_a_source` does an end-to-end check through the handler.

**Implementation:** Plain Python - no AI call. Use the RULE_ID regex from handbook_search.py to find all IDs in the reply, then filter to keep only those in passages, preserving reply order and removing duplicates.

### FR5: Handle empty search results gracefully
If ChromaDB returns no results (empty collection or no matches), `search()` returns an empty list `[]`. The handler already checks for this and falls back to asking Gemini without handbook context.

**Why:** Defensive programming. An empty list is clear and doesn't break the handler's logic.

**Test:** Implicit in the handler's `if passages:` check.

## Guardrails (What Must Never Happen)

### G1: Never show a hallucinated rule ID as a source
If Gemini's reply mentions a rule ID that wasn't in the passages (like FIN-099), that ID must never appear in the citations list. `found_rule_ids()` is the gatekeeper: it only returns IDs the search found.

**Enforcement:** Compare every ID found in the reply against the passages list. Only return IDs that exist in `[p["rule_id"] for p in passages]`.

**Test:** Success criterion #4 checks that asking about FIN-099 (which doesn't exist) shows no citation for it.

### G2: Never mix content from different rules
Each rule must be a separate passage. A rule's text must stop at the next rule heading, not run past it and swallow the next rule's content.

**Enforcement:** Use the RULE_ID_PATTERN to find all rule headings, then slice text between consecutive headings.

**Test:** `test_each_rule_has_its_id_title_and_text` checks FIN-001's text doesn't contain "FIN-003".

### G3: Never expose API keys
Keys stay in `.env` and are never printed or logged. The embedding and search functions read keys via `os.getenv()` but never output them.

**Enforcement:** No print statements with keys, no logging of the API client. The key check at Finish stage scans staged files.

### G4: Never modify given code
The download, cleaning, embedding storage in `build_index.py`, the `open_collection()` and `embed_question()` helpers in `handbook_search.py`, `handler.py`, and the locked test file must remain unchanged.

**Enforcement:** Only fill in the three functions: `split_into_rules()`, `search()`, `found_rule_ids()`. Check the execution plan confirms this.

## Success Criteria (How We Know It Works)

1. **Unit tests pass:** `uv run pytest tests/test_module2.py` shows all tests pass (1 live test skipped)
2. **Index builds with 12 rules:** `uv run build_index.py` ends with "Rules indexed: 12"
3. **Meal question cites FIN-001:** `uv run ask.py "What is my meal limit?" --as E012` returns JSON with citations listing FIN-001
4. **Made-up rule not cited:** `uv run ask.py "What does rule FIN-099 say?" --as E012` returns JSON with no citation for FIN-099
5. **All checks pass:** `uv run check.py` runs 7 checks and all show PASS

These five outputs will be quoted in the Code and test run stage to prove completion.

## How RAG Improves the Desk

**Without RAG (Module 1):** Gemini answers from its training data, which may not know FinWorks' rules at all.

**With RAG (Module 2):** Gemini answers from the actual handbook. The finance team can click through to the source rule and verify the answer. Hallucinated rule IDs are filtered out, so employees only see real sources.

**Tradeoff:** RAG adds complexity (index building, search, vector database) but buys accuracy and verifiability, which a finance helpdesk must have.
