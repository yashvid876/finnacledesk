# Requirements Verification Questions - Module 2

## Question 1: Rule text boundaries
When extracting a rule's text, what happens if there's content after the last rule (like "How to claim" at the end)?

**A.** Only extract text between consecutive rule headings; ignore anything after the last rule (recommended)  
**B.** Include everything from the last rule heading to the end of the document  
**C.** Stop at the first non-rule heading (like "## How to claim")  
**D.** Other (please describe)

**Why B:** A rule's text should include everything that belongs to it. The last rule (AUTO-001) has content after it ("AUTO-001 conditions", then "How to claim"), so stopping at the next heading (option C) or end of document (option B) both work. Looking at the test, it checks that FIN-001's text doesn't include "FIN-003", which means we stop at the next rule heading. For the last rule, we take everything to the end.

[Answer]:"From the end of its heading to the next rule heading, or to the end of the handbook."

---

## Question 2: Score calculation safety
When converting Chroma's distance to a score (1 - distance), what if the distance is negative or greater than 1?

**A.** Trust Chroma; don't add bounds checking (cosine distance is always 0-2)  
**B.** Clamp the score between 0 and 1 using max(0, min(1, score)) (recommended)  
**C.** Raise an error if distance is out of range  
**D.** Other (please describe)

**Why B:** The rule says "kept between 0 and 1". While cosine distance should be 0-2 theoretically, clamping is defensive and prevents edge cases from causing problems downstream (like negative confidence scores in the UI).

[Answer]:"1 minus the cosine distance, kept between 0 and 1."

---

## Question 3: Rule ID extraction order
When finding rule IDs in the reply, what if the same ID appears multiple times?

**A.** Return each ID only once, in the order it first appears (recommended)  
**B.** Return all occurrences, including duplicates  
**C.** Return IDs in the order they appear in the passages, not the reply  
**D.** Other (please describe)

**Why A:** The docstring says "in the order the reply first names them." The UI shows each cited rule once, so duplicates would be confusing. The test shows "FIN-001" appearing twice in the reply but returning only once in the list.

[Answer]:"Each ID once, in the order the reply first names it, and only IDs the search returned. Plain Python, no AI call."

---

## Question 4: Case sensitivity for rule IDs
Should rule ID matching be case-sensitive?

**A.** Yes, only match exact uppercase IDs like FIN-001 (recommended)  
**B.** No, match case-insensitively (fin-001, Fin-001, FIN-001 all match)  
**C.** Other (please describe)

**Why A:** The handbook uses uppercase (FIN-001, AUTO-001), the pattern matches uppercase, and Gemini is instructed to cite uppercase IDs. Case-insensitive matching would catch user typos but might also catch false positives in unrelated text.

[Answer]:"Yes, an exact match, as the given RULE_ID pattern in handbook_search.py does."

---

## Question 5: Empty search results
What should search() return if the collection is empty or the query fails?

**A.** Return an empty list [] (recommended)  
**B.** Raise an exception  
**C.** Return a list with a placeholder passage  
**D.** Other (please describe)

**Why A:** The handler already checks `if passages:` and falls back gracefully to asking Gemini without handbook context. An empty list is the clearest signal that no passages were found.

[Answer]:"Return an empty list only when the search finds nothing. If the index hasn't been built, the given open_collection() raises a clear error asking to run build_index.py, and search() doesn't catch that error, so I see it."

---

## Assumptions

1. The handbook format is consistent: every rule starts with `### **RULE-ID Title**` matching the given `RULE_ID_PATTERN`
2. Rule IDs are unique across the handbook (no duplicate FIN-001s)
3. ChromaDB's `query()` method returns results in order of increasing distance (closest first)
4. The `embed_question()` function always returns a valid vector of the correct dimension
5. Gemini will cite rules using their exact ID format (FIN-001, not "fin-001" or "rule FIN-001:")
6. The TOP_K constant (5 passages) is sufficient for most questions
7. The score threshold for "verified" confidence (0.7) is already set in handler.py and doesn't need to be in these functions
