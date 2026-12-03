
Page
1
of 2
# Scout – AI Business Analyst Agent
**[ Try the live app](https://mbscoutfall26.streamlit.app/)** · Built by [Max Brewer](https://www.linkedin.com/in/maxwellbrewer)

Scout is an AI agent that works as a Business Analyst for **The Keepsake**, an
online gift retailer. Employees ask business questions in plain English, for
example *"Which products drove the most revenue?"* or *"What is our return
policy?"*. Scout decides where to find the answer: it writes and runs SQL against
the sales database, looks up expense data, or searches company documents. It then
explains the result in business terms.
---
## The problem
Business teams often have simple data questions but have to wait for an analyst to
pull the numbers. Scout lets anyone in the company get answers from the company's
own data and documents, without knowing SQL.
## What I built
- **An AI agent that chooses its own tools.** Scout decides, for each question,
whether to query the database, look up expenses, search documents, or answer from
general knowledge. It can combine several steps for one question.
- **Text-to-SQL.** Scout turns plain-English questions into SQLite queries on the
transaction records. Only read-only `SELECT` queries are allowed, and failed
queries are returned to the agent so it can correct them.
- **Retrieval-Augmented Generation (RAG).** Company policy and strategy documents
are split into chunks, embedded and stored in a FAISS vector index. Scout retrieves
the most relevant chunks to answer policy questions.
- **Guardrails against made-up numbers.** The system prompt requires Scout to base
every company figure on actual tool results and to say so when the data isn't
available.
- **A deployed web app** built with Streamlit, with conversation memory.
## Example questions
| Question | How Scout answers it |
|---|---|
| "Which 5 products brought in the most revenue?" | Writes and runs a SQL query on
the transaction database |
| "What are the combined expenses for France and the UK?" | Calls the expense tool
|
| "Can customers return personalized items?" | Searches the company policy
documents (RAG) |
| "What is customer lifetime value?" | Answers from general business knowledge |
## How it works
```mermaid
flowchart LR
U[User question] --> A[Streamlit app]
A --> R[Search company documents<br/>FAISS vector store]
R --> AG[Scout agent<br/>GPT-4o-mini + system prompt]
AG -->|needs sales data| SQL[SQL query tool<br/>SQLite database]
AG -->|needs expenses| EXP[Expense tools<br/>CSV data]
SQL --> AG
EXP --> AG
AG --> ANS[Answer in business terms]
```
**Tech stack:** Python · LangChain · OpenAI API (GPT-4o-mini, embeddings) · FAISS ·
SQLite · pandas · Streamlit
## Design decisions and what I learned
<!-- This is the most valuable section for an interviewer. Write 3–4 points in your
own words, about real problems you hit. Examples of the kind of thing to write: -->
- **Tool descriptions drive behavior.** <!-- e.g. how rewording a tool's docstring
fixed the agent choosing the wrong tool -->
- **Debugging silent failures.** <!-- e.g. a tool error the agent quietly worked
around, and how you traced it -->
- **Preventing made-up figures.** <!-- e.g. how you tested for invented numbers and
what you changed in the prompt -->
## Limitations and next steps
- Scout retrieves documents for every question, even when only a tool is needed. A
next step would be to make document search a tool the agent can choose to call.
- <!-- Add your own: what would you improve with more time? -->
---
## Run it locally
```bash
git clone https://github.com/YOUR-USERNAME/YOUR-REPO.git
cd YOUR-REPO
pip install -r requirements.txt
```
Add your OpenAI API key to `.streamlit/secrets.toml`:
```toml
OPENAI_API_KEY = "your-key-here"
```
Then run `streamlit run app.py`.
**Project files:** `app.py` (Streamlit interface) · `Scout_step5.py` (agent, system
prompt, RAG retrieval) · `Scout_tools.py` (tools) · `faiss_index/` (document vector
store) · `tool_files/` (expenses CSV and transaction database)
---
*Built as part of [BSAN 400] at [University of Kansas], Fall 2026. The Keepsake is a
fictional company; the data is for educational purposes.*
