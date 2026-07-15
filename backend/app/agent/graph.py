"""
This file builds the LangGraph agent.

We use LangGraph's prebuilt "ReAct agent" - this gives us a graph with two nodes:
  - an "agent" node (the LLM decides what to do)
  - a "tools" node (runs whichever tool the LLM picked)
The graph loops between these two nodes until the LLM has a final answer.

Role of the LangGraph agent in managing HCP interactions:
The agent acts as the "brain" behind the AI chat panel on the Log Interaction
screen. Instead of the sales rep manually filling every field of the form,
they can just type in plain English what happened during a visit
(e.g. "Met Dr. Sharma, discussed OncoBoost trial results, she seemed positive").
The agent reads this message, decides which tool(s) it needs
(search for the HCP -> log the interaction -> maybe suggest a follow-up),
extracts the structured data using the LLM, and calls the right tool with
the right arguments. This removes manual data entry work for the rep and
keeps the CRM database consistently updated.
"""

import os
from langchain_groq import ChatGroq
from langgraph.prebuilt import create_react_agent
from sqlalchemy.orm import Session

from .tools import build_tools

SYSTEM_PROMPT = """You are an AI assistant inside a pharma CRM, helping a field
sales representative log their interactions with Healthcare Professionals (HCPs).

- If the user describes a meeting/call, extract the HCP name, topics discussed,
  sentiment, outcomes and follow-up actions, then use the log_interaction tool.
- If you don't know the HCP's id, use search_hcp first.
- If the user asks to change something already logged, use edit_interaction.
- If the user asks about past visits, use get_interaction_history.
- If the user asks what to do next, use suggest_follow_up.
- Keep your replies short and friendly, like a helpful assistant, not a robot.
"""


def get_llm():
    return ChatGroq(
        model=os.getenv("GROQ_MODEL", "gemma2-9b-it"),
        api_key=os.getenv("GROQ_API_KEY"),
        temperature=0.3,
    )


def run_agent(db: Session, user_message: str) -> str:
    """Builds a fresh agent (bound to this request's db session) and runs one turn."""
    llm = get_llm()
    tools = build_tools(db, llm)

    agent = create_react_agent(llm, tools, state_modifier=SYSTEM_PROMPT)

    result = agent.invoke({"messages": [("user", user_message)]})

    # the last message in the returned state is the agent's final reply
    final_message = result["messages"][-1]
    return final_message.content
