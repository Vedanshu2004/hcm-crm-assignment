"""
Tools used by our LangGraph agent.

The agent is like a smart assistant for a field sales representative.
It can call any of these 5 tools depending on what the user asks in the chat box.

Two tools are compulsory as per the assignment:
  1. log_interaction  -> saves a new HCP interaction to the database
  2. edit_interaction -> updates an already saved interaction

The other 3 tools help the agent be genuinely useful for a sales rep:
  3. search_hcp          -> find an HCP by name
  4. get_interaction_history -> see past interactions with an HCP
  5. suggest_follow_up   -> uses the LLM to suggest next steps based on the interaction notes
"""

from langchain_core.tools import tool
from sqlalchemy.orm import Session
from datetime import datetime

from .. import models


def build_tools(db: Session, llm):
    """
    We build the tools inside a function so that each tool has access to the
    current database session (db) and the LLM, without using any global variables.
    """

    @tool
    def search_hcp(name: str) -> str:
        """Search for a Healthcare Professional (HCP) by name and return matching HCPs with their id."""
        matches = db.query(models.HCP).filter(models.HCP.name.ilike(f"%{name}%")).all()
        if not matches:
            return f"No HCP found matching '{name}'."
        return "\n".join(
            f"id={h.id}, name={h.name}, specialty={h.specialty}, hospital={h.hospital}"
            for h in matches
        )

    @tool
    def log_interaction(
        hcp_id: int,
        interaction_type: str = "Meeting",
        topics_discussed: str = "",
        sentiment: str = "Neutral",
        outcomes: str = "",
        follow_up_actions: str = "",
    ) -> str:
        """
        Log a new interaction with an HCP.
        Use this when the user describes a meeting/call they had with a doctor,
        for example: 'Met Dr. Smith, discussed Product X efficacy, positive sentiment'.
        Extract the important details (topics discussed, sentiment, outcomes, follow-ups)
        from the user's message before calling this tool.
        """
        hcp = db.query(models.HCP).filter(models.HCP.id == hcp_id).first()
        if not hcp:
            return f"No HCP found with id {hcp_id}. Use search_hcp first to find the correct id."

        interaction = models.Interaction(
            hcp_id=hcp_id,
            interaction_type=interaction_type,
            date_time=datetime.utcnow(),
            topics_discussed=topics_discussed,
            sentiment=sentiment,
            outcomes=outcomes,
            follow_up_actions=follow_up_actions,
        )
        db.add(interaction)
        db.commit()
        db.refresh(interaction)

        return f"Interaction logged successfully with id={interaction.id} for HCP '{hcp.name}'."

    @tool
    def edit_interaction(
        interaction_id: int,
        topics_discussed: str = "",
        sentiment: str = "",
        outcomes: str = "",
        follow_up_actions: str = "",
    ) -> str:
        """
        Edit/update an interaction that was already logged.
        Only pass the fields that need to change, leave others blank.
        """
        interaction = db.query(models.Interaction).filter(
            models.Interaction.id == interaction_id
        ).first()

        if not interaction:
            return f"No interaction found with id {interaction_id}."

        if topics_discussed:
            interaction.topics_discussed = topics_discussed
        if sentiment:
            interaction.sentiment = sentiment
        if outcomes:
            interaction.outcomes = outcomes
        if follow_up_actions:
            interaction.follow_up_actions = follow_up_actions

        db.commit()
        return f"Interaction id={interaction_id} updated successfully."

    @tool
    def get_interaction_history(hcp_id: int) -> str:
        """Get the past logged interactions for a given HCP id, most recent first."""
        interactions = (
            db.query(models.Interaction)
            .filter(models.Interaction.hcp_id == hcp_id)
            .order_by(models.Interaction.date_time.desc())
            .all()
        )
        if not interactions:
            return "No past interactions found for this HCP."

        lines = []
        for i in interactions:
            lines.append(
                f"[{i.date_time.date()}] type={i.interaction_type}, "
                f"topics={i.topics_discussed}, sentiment={i.sentiment}, outcomes={i.outcomes}"
            )
        return "\n".join(lines)

    @tool
    def suggest_follow_up(interaction_notes: str) -> str:
        """
        Suggest 2-3 short, practical follow-up actions for a sales rep based on
        the notes of an interaction. Useful when the user asks 'what should I do next'.
        """
        prompt = (
            "You are helping a pharma sales representative. Based on these interaction "
            "notes, suggest 2-3 short, practical follow-up actions as a bullet list.\n\n"
            f"Notes: {interaction_notes}"
        )
        response = llm.invoke(prompt)
        return response.content

    return [search_hcp, log_interaction, edit_interaction, get_interaction_history, suggest_follow_up]
