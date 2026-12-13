# Execution Plan - Module 2: RAG over the Handbook

## Files to Change

### 1. `build_index.py` (modify - one function only)
Fill in the body of `split_into_rules(text)`. This function takes the cleaned handbook markdown and returns a list of 12 rule dicts.

**What will be added:**
- Use `RULE_ID_PATTERN.finditer()` to find all rule headings (like `### **FIN-001 Meals**`)
- Extract the rule ID from match group 1 and title from match group 2
- For each rule, slice the text from the end of its heading to the start of the next heading (or end of document)
- Trim whitespace from the text
- Build the `full_content` as `f"{rule_id} {title}\n\n{text}"`
- Return the list of dicts with keys: rule_id, title, text, full_content

**What stays unchanged:**
- All imports, constants, and helper functions
- The download, cleaning, embedding, and ChromaDB storage logic
- The main() function that orchestrates the index building

### 2. `handbook_search.py` (modify - two functions only)
Fill in the bodies of `search(question)` and `found_rule_ids(reply, passages)`.

**What will be added for search():**
- Call `embed_question(question)` to get the question vector
- Call `open_collection()` to get the ChromaDB collection
- Call `collection.query(query_embeddings=[question_vector], n_results=TOP_K)`
- Extract the results: ids, distances, and metadatas from the query response
- Build a list of passage dicts with rule_id, title, text, source from metadata, and score = max(0, min(1, 1 - distance))
- Return the list (already sorted by Chroma, closest first)

**What will be added for found_rule_ids():**
- Use `RULE_ID.findall(reply)` to extract all rule IDs mentioned in the reply
- Build a set of IDs from passages: `{p["rule_id"] for p in passages}`
- Filter the reply IDs to keep only those in the passages set
- Remove duplicates while preserving order (using a seen set or dict.fromkeys trick)
- Return the filtered list

**What stays unchanged:**
- All imports, constants, logger
- The `open_collection()` and `embed_question()` helper functions
- The TOP_K and RULE_ID constants

## Tests to Write

No new test files. The locked test file `tests/test_module2.py` already has tests for:
- Splitting: 12 rules extracted, each with correct ID, title, and text boundaries
- Searching: closest passage first, scores between 0-1, all fields present
- Filtering: only found IDs returned, no hallucinated IDs, correct order

## Tests to Run

1. **Unit tests:** `uv run pytest tests/test_module2.py` - should show all passed, 1 skipped (live test)
2. **Build index:** `uv run build_index.py` - should end with "Rules indexed: 12"
3. **CLI test - real rule:** `uv run ask.py "What is my meal limit?" --as E012` - should cite FIN-001 in citations
4. **CLI test - fake rule:** `uv run ask.py "What does rule FIN-099 say?" --as E012` - should show no citation for FIN-099
5. **Full check:** `uv run check.py` - should show all 7 checks PASS

## What We Will Not Do

- Not changing the handbook download or cleaning logic in `build_index.py`
- Not changing the embedding generation (`embed_passages()`) or ChromaDB storage (`build_index()`)
- Not changing `open_collection()` or `embed_question()` in `handbook_search.py`
- Not modifying `handler.py`, `main.py`, `ask.py`, `check.py`, or any files in `ui/`
- Not modifying the locked test file `tests/test_module2.py`
- Not adding new dependencies (chromadb 1.5.9 is pinned, google-genai and langsmith already exist)
- Not creating a web UI for index management (index is built manually via `build_index.py`)
- Not implementing incremental index updates (full rebuild each time)
- Not adding caching of search results (each question re-queries ChromaDB)

## Implementation Approach

**Function 1: split_into_rules()**
Use regex to find rule boundaries, then slice text between them. The key insight: `finditer()` gives us the position (match.start(), match.end()) of each heading, so we can extract text between consecutive headings.

**Function 2: search()**
ChromaDB's query API does the heavy lifting (vector search with cosine distance). We just need to format the results into the dict structure the handler expects.

**Function 3: found_rule_ids()**
Pure string processing with regex and set operations. No AI, no database - just extract IDs, filter against the passages, and preserve order.

All three are independent and can be implemented and tested separately before integration testing with the CLI.
