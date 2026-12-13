# G.U.I.D.E. State - Module 3b

## Current Stage
Finish (staging and commit)

## Stages Completed
- Start
- Requirements
- Execution Plan
- Code Generation Plan
- Code and Test Run
- Finish

## Module
Module 3b: The guard and the agent

## What This Module Delivers
Two functions:
1. `guard.refusal_for()`: refuses questions about another employee's claims before any AI call
2. `agent.answer()`: a LangGraph agent that calls tools (search_handbook, get_my_expense_claims) and answers

## Notes
- Module 1: Chat page and handler foundation
- Module 2: Handbook search with ChromaDB (search_handbook tool)
- Module 3a: MCP server with get_my_expense_claims tool
- Now: Building the guard (pre-AI refusal) and the agent (tool-calling loop)
