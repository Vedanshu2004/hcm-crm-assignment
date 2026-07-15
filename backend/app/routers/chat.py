from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from .. import schemas
from ..database import get_db
from ..agent.graph import run_agent

router = APIRouter(prefix="/api/chat", tags=["AI Chat"])


@router.post("/", response_model=schemas.ChatResponse)
def chat_with_agent(data: schemas.ChatRequest, db: Session = Depends(get_db)):
    """
    This is the endpoint the AI Assistant chat panel talks to.
    The user's free-text message goes to the LangGraph agent, which decides
    which tool(s) to call (e.g. log_interaction) and returns a reply.
    """
    reply = run_agent(db, data.message)
    return schemas.ChatResponse(reply=reply)
