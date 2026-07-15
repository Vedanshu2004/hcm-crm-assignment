# AI-First CRM — HCP Module (Log Interaction Screen)

This project is my submission for the assignment. It is a small CRM screen that lets a
pharma field representative log an interaction with a Healthcare Professional (HCP)
either by filling a normal form, or by just chatting with an AI assistant in plain English.

---

## Tech Stack Used

| Layer          | Technology                                  |
|----------------|----------------------------------------------|
| Frontend       | React + Redux Toolkit                        |
| Backend        | Python + FastAPI                             |
| AI Agent       | LangGraph (ReAct agent)                      |
| LLM            | Groq — `gemma2-9b-it`                        |
| Database       | SQLite by default (works with Postgres/MySQL too, see below) |
| Font           | Google Inter                                 |

---

## Project Structure

```
hcp-crm/
├── backend/
│   ├── app/
│   │   ├── main.py              # FastAPI app, starts here
│   │   ├── database.py          # DB connection setup
│   │   ├── models.py            # HCP & Interaction tables
│   │   ├── schemas.py           # Request/response validation
│   │   ├── agent/
│   │   │   ├── tools.py         # 5 LangGraph tools
│   │   │   └── graph.py         # Builds & runs the LangGraph agent
│   │   └── routers/
│   │       ├── hcp.py           # GET /api/hcps
│   │       ├── interactions.py  # CRUD for interactions (form flow)
│   │       └── chat.py          # POST /api/chat (AI chat flow)
│   ├── requirements.txt
│   └── .env.example
│
└── frontend/
    ├── public/index.html
    └── src/
        ├── App.js
        ├── index.js
        ├── api/api.js            # axios calls to backend
        ├── store/                # Redux slices (interaction form + chat)
        └── components/
            ├── LogInteractionScreen.jsx
            ├── InteractionForm.jsx     # left side — structured form
            └── AIChatPanel.jsx         # right side — AI chat assistant
```

---

## How to Run

### 1. Backend

```bash
cd backend
python -m venv venv
source venv/bin/activate        
pip install -r requirements.txt

uvicorn app.main:app --reload
```
Backend will run at `http://localhost:8000`. Interactive API docs are auto-available at
`http://localhost:8000/docs`.


### 2. Frontend

```bash
cd frontend
npm install
npm start
```
Frontend will run at `http://localhost:3000`.


## LangGraph Agent — Design Notes

### Role of the agent
The agent sits behind the "AI Assistant" chat box on the right of the Log Interaction
screen. A sales rep can type something like:

> "Met Dr. Sharma, discussed OncoBoost trial results, she seemed positive, follow up next month"

instead of filling every form field by hand. The agent reads this message, figures out
which HCP is being referred to, pulls out the important details (topics, sentiment,
outcomes, follow-ups) using the LLM, and calls the right tool to save it — turning
unstructured text into a structured CRM record automatically.

### The 5 Tools

| Tool | Purpose |
|------|---------|
| **`log_interaction`** *(required)* | Saves a new interaction. The LLM extracts topics, sentiment, outcomes and follow-ups from the rep's message, and this tool writes that structured data into the database. |
| **`edit_interaction`** *(required)* | Updates an already-saved interaction (e.g. "actually change the sentiment to positive") without creating a duplicate record. |
| `search_hcp` | Looks up an HCP by name and returns their id, so the agent knows which HCP to attach the interaction to. |
| `get_interaction_history` | Fetches past interactions for an HCP, useful when the rep asks "what did I discuss with Dr. Smith last time?" |
| `suggest_follow_up` | Uses the LLM to suggest 2–3 practical next steps based on the interaction notes — this is what powers the "AI Suggested Follow-ups" section on the form. |

The agent is built using LangGraph's prebuilt `create_react_agent`, which wires the LLM
and tools into a loop: the LLM decides which tool to call → the tool runs → the result
goes back to the LLM → it either calls another tool or gives a final reply.

## What I Understood From This Task

The goal was to design the "brain" of an AI-first CRM feature, not just a UI. The
important part is that the same underlying data (an HCP interaction) can be created in
two different ways — a traditional form, or a natural conversation — and both end up in
the same database through the same tools. I kept the code intentionally simple: a small
number of tables, small REST endpoints, and 5 clearly-scoped LangGraph tools, so that
the logic is easy to follow and extend later (e.g. adding voice-note summarization or a
real CRM database).

---

## Notes for the Video Recording

Suggested flow for the 10–15 min submission video:
1. Show the Log Interaction screen (form on the left, chat on the right).
2. Fill the form manually and submit — show it appear via `/api/interactions`.
3. Use the chat panel to log an interaction in plain English — show `log_interaction` tool firing.
4. Ask the assistant "what did I discuss with Dr. Smith before?" — shows `get_interaction_history`.
5. Ask it to edit something you just logged — shows `edit_interaction`.
6. Ask "what should I do next?" — shows `suggest_follow_up`.
7. Search an HCP by name in chat — shows `search_hcp`.
8. Briefly walk through the folder structure and explain the agent (`agent/graph.py`, `agent/tools.py`).
