"""
Pydantic schemas used to validate request/response data.
"""

from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class HCPOut(BaseModel):
    id: int
    name: str
    specialty: str
    hospital: str

    class Config:
        from_attributes = True


class InteractionCreate(BaseModel):
    hcp_id: int
    interaction_type: str = "Meeting"
    attendees: Optional[str] = ""
    topics_discussed: Optional[str] = ""
    materials_shared: Optional[str] = ""
    samples_distributed: Optional[str] = ""
    sentiment: Optional[str] = "Neutral"
    outcomes: Optional[str] = ""
    follow_up_actions: Optional[str] = ""


class InteractionUpdate(BaseModel):
    interaction_type: Optional[str] = None
    attendees: Optional[str] = None
    topics_discussed: Optional[str] = None
    materials_shared: Optional[str] = None
    samples_distributed: Optional[str] = None
    sentiment: Optional[str] = None
    outcomes: Optional[str] = None
    follow_up_actions: Optional[str] = None


class InteractionOut(BaseModel):
    id: int
    hcp_id: int
    interaction_type: str
    date_time: datetime
    attendees: str
    topics_discussed: str
    materials_shared: str
    samples_distributed: str
    sentiment: str
    outcomes: str
    follow_up_actions: str

    class Config:
        from_attributes = True


class ChatRequest(BaseModel):
    message: str
    hcp_id: Optional[int] = None


class ChatResponse(BaseModel):
    reply: str
