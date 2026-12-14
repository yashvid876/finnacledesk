# Your interview checklist

Eight questions an interviewer is likely to ask about a project like this. At the end of each module, fill in the rows that module covers, **from your own build**: the file that does it, what you saw in a done check, and one number from the steps under a reply or from LangSmith. By the end of Module 6, this page is your script.

Page 01 copies this file into your `FinnacleDesk` project; fill it in there. Git saves it with your work, and the starters never overwrite it.

Some answers come from what **you** built, and some from the full FinnacleDesk your facilitator shows. Say which is which: "I built the claims tool; the full version adds an allow-list of tools" is a strong, honest answer.

| # | The question | Modules that give you the answer | What to point to |
|---|---|---|---|
| 1 | Walk me through your architecture. Why this many parts? | 1, 3a, 3b, 6 | The chat page, the server, `handle()`, the agent and its tools; what you would not add, and why |
| 2 | How do you know the AI's answer is right? | 2, 6 | The rule ID quoted from the search; the code that removes a made-up rule ID; your evals |
| 3 | What is the agent not allowed to do, and how is that enforced? | 3a, 3b, 4, 5 | The claims tool with no employee-ID input; the refusal before any AI call; the 4-call limit; the code deciding the claim; the manager's approval |
| 4 | What happens when the model's API fails or limits you? | 1 | Three tries with a growing wait, then an apology; the Wi-Fi done check |
| 5 | What data goes to the model, and should it? | 1, 3a | Made-up data only; keys in `.env`; the asker never taken from the message |
| 6 | Which data structure or algorithm does your system rely on, and why? | 2, 3b, 4, 5 | See the table below |
| 7 | What does one answer cost, and how slow is it? | 1 to 4, 6 | The tokens and seconds under a reply; the cost in LangSmith; why Module 3b needs two or three AI calls; the cost and latency lines in your eval report |
| 8 | What did you build, and how did you work? | All | Your Git tags; the piece you built in each module and what was given; Kiro's notes in `guide-history`; one Kiro recommendation you rejected, and why |

## The data structures and algorithms in your build (question 6)

| Module | Where | What it is | Why it matters |
|---|---|---|---|
| 1 | The retries | A wait that doubles each time (exponential backoff) | Gives a busy service room to recover |
| 2 | The handbook search | Vectors compared by similarity; the best k kept (top-k) | Finds meaning, not matching words |
| 2 | The rule-ID check | A set of the IDs the search returned | Membership is checked in one step, however many rules there are |
| 3b | The agent | A graph: a model step, a tool step, and an edge that checks the limits | The path is fixed and testable; it can't loop forever |
| 3b | The guard | A pattern match on staff IDs, before any AI call | No wording can reach the model with someone else's ID |
| 4 | The rule card | A decision table, read from a file | A limit changes without a code change |
| 4 | The duplicate check | A set of (vendor, date) pairs from the employee's earlier claims | Each duplicate check is one lookup, however many claims there are |
| 5 | The claim's life | A state machine: waiting, then approved or rejected | No claim can skip a step or go back |
| 5 | Exactly once | One conditional update, with a signature (a hash) on the link | The first click wins; a changed link is refused |

## Your notes

For each question, write two or three sentences in your own words, with one real number or file name from your build.

1. Module 1: There is a chat page that sends message to the server using the handler by executing the main.py. The handler calls the gemini api which does the processing of information and later delivers the output.
    Module 3a: FinnacleDesk has a chat page that communicates with the user, the user's query is handled by the handler() function in the backend and by MCP. MCP communicates with get_my_expense_claims.
    Module 3b: In this module,I added a LangGraph agent that decides which tool to call.
    Module 6: FinnacleDesk separates the application logic,business rules and evaluation system.This makes each part easier to maintain,test and debug. The evaluation scenarios are separate so we can check AI behaviour without changing the application code.

2. Module 2: The response comes from the handbook itself, the model searches from the handbook's rules hence it does not hallucinate.
    Module 6: We use evals in known scenarios where we already know the expected results.

3. Module 3a: The agent is not allowed to access some other user's claims by specifying their user id. The model also accesses the user's id through the system provided meta data to access the claims.
    Module 3b: The agent cannot access another employee's claims or make unlimited AI calls. In agent.py, I used MAX_AI_CALLS = 4 to prevent infinite loops and unnecessary API costs.
    Module 4: The agent cannot approve claims and make decisions on its own, it needs approval of the manager for it. Gemini just makes decisions using rules defined in decide_claims(). This keeps the decisions safe from prompt injection.
    Module 5: The agent is not allowed to make decisions on its own, it needs to wait for manager's approval, the manager makes the decisions.We enforce this using HMAC-SHA256, signature verification with hmac.compare_digest(), and human approval through the manager's interface.

4. Module 1: When the model's api fails it tries 3 times using exponential backoff. If the 1st attempt fails, wait for 1 sec and try again. If 2nd attempt fails, wait for 2 secs and try again. And the last attempt raises GeminiAPIError

5. Module 1: Only the user's question goes to the model.
    Module 3a: The user's id from the meta data is passed to the model by the system. It should be sent to the model since the model can directly check the user's claim on user's behalf.

6. Module 2: We use K-most similar search algorithm, so chromadb retrieves only k-most similar passages that match the user's request.
    Module 3b: We have used graphs for LangGraphs and Regex to identify user ids.
    Module 4: A set (vendor,date) is used for keeping a track of duplicates. The vendor names are normalized to track the duplicates.
    Module 5: We use HMAC-SHA256 for secure link signing and a guarded SQL UPDATE for the first-click-wins mechanism.

7. Module 1: Input costs 44 tokens and output costs 38 tokens according to the tests and it took 0.9 seconds.
    Module 4: One answer costs 0.01 dollars, total number of tokens used are 25K, P50 latency is 1.48s and P99 latency is 18.45s according to LangSmith. Number of input tokens=7.66K and number of output tokens=0.903K according to google ai studio.
    Module 6: MODEL_MODE=replay uv run pytest evals showed "14 of 14 passed" with hallucination rate 0%, cost $0.0090 estimate, median latency 3.73s
    Cost: 16 AI calls, 16752 input and 1598 output tokens in total (from the recorded usage_metadata), plus 3 embedding calls with 23 input tokens. 

8. Module 1: I built the gemini api call function usimg Kiro. I made sure that Kiro followed the execution-plan.md and code-generation.md
    Module 2: I implemented RAG(retrieval augmented generation) of searching certain rules from the handbook by passing the rules as chunks. It was coded using Kiro. It uses gemini embeddings and chromadb.
    Module 3a: I built get_my_expense_claims MCP tool using Kiro coding agent. I tested the module using test_module3a.py. I verified that the model only returns only that user's claims and sorted in descending order.
    Module 3b: I built the LangGraph agent that imposes guardrails before the agent is called. I followed the requirements.md, execution-plan.md to create this module using Kiro.
    Module 4: I implemented decide_claim() in claim_rules.py using Python to enforce meal limits(FIN-001), the 30-day deadline(FIN-003) and duplicate checks(FIN-008). I followed the G.U.I.D.E. workflow with Kiro and reviewed each stage.
    Module 5: I built the manager approval workflow using Kiro. I implemented four functions in links.py: sign(), make_token(), check_token(), and record_decision(). I reviewed the requirements and implementation plans, tested the functions using pytest, and verified that tampered links were rejected and first click wins mechanism was implemented.
    Module 6: I added two evaluation scenarios in evals/scenarios.yaml to test normal receipt processing and prompt injection using Kiro.I reviewed the requirements and implementation plans and ran the evaluations in replay mode.
