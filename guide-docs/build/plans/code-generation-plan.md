# Code Generation Plan - Module 2: RAG over the Handbook

This plan breaks down the implementation into small, verifiable steps. Each checkbox will be ticked as the step is completed.

## Part A: Implement split_into_rules() in build_index.py

### Step 1: Find all rule headings using the given pattern
- [x] Use `RULE_ID_PATTERN.finditer(text)` to find all matches of `### **RULE-ID Title**`
- [x] Store the matches in a list so we can iterate and get positions
- [x] Each match has the rule ID in group 1 and title in group 2

**Why:** The regex gives us both the rule metadata (ID, title) and the position in the text where each rule starts.

### Step 2: Extract text between consecutive rule headings
- [x] For each match, calculate where the rule's text starts (after the heading line)
- [x] Find the start position of the next rule (or end of document if it's the last rule)
- [x] Slice the text between these positions
- [x] Strip leading/trailing whitespace

**Why:** Each rule's content runs from its heading to the next heading. Using positions from finditer() makes the slicing precise.

### Step 3: Build and return the list of rule dicts
- [x] For each match, create a dict with rule_id, title, text
- [x] Add full_content as `f"{rule_id} {title}\n\n{text}"`
- [x] Return the list

**Why:** This structure matches what the embedding and storage functions expect, and what the tests verify.

## Part B: Implement search() in handbook_search.py

### Step 4: Get the question vector and collection
- [x] Call `embed_question(question)` to get the question as a vector
- [x] Call `open_collection()` to get the ChromaDB collection
- [x] Handle the case where the collection doesn't exist (let the error propagate - open_collection already gives a clear message)

**Why:** We need the vector to query ChromaDB, and the collection to query against. The given helpers already handle errors.

### Step 5: Query ChromaDB for the TOP_K closest passages
- [x] Call `collection.query(query_embeddings=[question_vector], n_results=TOP_K)`
- [x] The query returns a dict with keys: ids, distances, metadatas, documents
- [x] Each is a list (or list of lists), with one entry per result

**Why:** ChromaDB's query method takes a list of vectors (we have one) and returns the closest stored vectors by cosine distance.

### Step 6: Build passage dicts with scores
- [x] Loop through the results (zip ids[0], distances[0], metadatas[0])
- [x] For each result, extract rule_id, title, text, source from metadata
- [x] Calculate score as `max(0, min(1, 1 - distance))` to clamp between 0 and 1
- [x] Build a dict with all fields including score
- [x] Return the list (already sorted by ChromaDB, closest first)

**Why:** The handler expects each passage as a dict with metadata fields plus score. Clamping prevents edge cases from causing negative or >1 scores.

## Part C: Implement found_rule_ids() in handbook_search.py

### Step 7: Extract all rule IDs from the reply
- [x] Use `RULE_ID.findall(reply)` to get all matches of the pattern (like FIN-001, AUTO-001)
- [x] This returns a list of ID strings in the order they appear in the reply

**Why:** The regex pattern in handbook_search.py is already defined for this purpose. findall() gives us every occurrence.

### Step 8: Filter to keep only IDs the search found
- [x] Build a set of passage IDs: `{p["rule_id"] for p in passages}`
- [x] Filter the reply IDs to keep only those in the passage set
- [x] Use dict.fromkeys() to remove duplicates while preserving order: `list(dict.fromkeys(id for id in reply_ids if id in passage_ids))`
- [x] Return the filtered list

**Why:** Sets give O(1) lookup to check if an ID was found. dict.fromkeys() is a Python idiom for deduplication that preserves insertion order (unlike set()).

## Part D: Test the implementation

### Step 9: Run unit tests
- [x] Run `uv run pytest tests/test_module2.py`
- [x] Verify all tests pass (1 live test skipped)
- [x] Fix any failures before proceeding

**Why:** Unit tests use fake data, so they catch logic errors without needing a real index or API key.

### Step 10: Build the real index
- [x] Run `uv run build_index.py`
- [x] Verify it ends with "Rules indexed: 12"
- [x] Check that chroma_data/ directory is created

**Why:** This tests split_into_rules() with the real handbook and creates the index needed for CLI tests.

### Step 11: Test with CLI - real rule
- [x] Run `uv run ask.py "What is my meal limit?" --as E012`
- [x] Verify the JSON output has citations with FIN-001
- [x] Check that only rules mentioned in the reply appear in citations

**Why:** End-to-end test shows search() and found_rule_ids() work together with real Gemini and the real index.

### Step 12: Test with CLI - fake rule
- [x] Run `uv run ask.py "What does rule FIN-099 say?" --as E012`
- [x] Verify the JSON output has no citation for FIN-099
- [x] The reply should say the rule doesn't exist or isn't in the handbook

**Why:** This confirms found_rule_ids() filters out hallucinated IDs, which is critical for trust.

### Step 13: Run full check suite
- [x] Run `uv run check.py`
- [x] Verify all 7 checks show PASS
- [x] This includes the chat endpoint test

**Why:** Confirms the entire system (web server, handler, search, AI) works together.
