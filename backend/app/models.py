"""
Database tables (models) for the HCP CRM.

Two simple tables are enough for this assignment:
1. HCP           -> the doctor / healthcare professional
2. Interaction   -> a single logged interaction with an HCP
"""

from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime

from .database import Base


class HCP(Base):
    __tablename__ = "hcps"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(120), nullable=False)
    specialty = Column(String(120), default="")
    hospital = Column(String(120), default="")

    interactions = relationship("Interaction", back_populates="hcp")


class Interaction(Base):
    __tablename__ = "interactions"

    id = Column(Integer, primary_key=True, index=True)
    hcp_id = Column(Integer, ForeignKey("hcps.id"), nullable=False)

    interaction_type = Column(String(50), default="Meeting")   # Meeting / Call / Email
    date_time = Column(DateTime, default=datetime.utcnow)
    attendees = Column(String(255), default="")
    topics_discussed = Column(Text, default="")
    materials_shared = Column(Text, default="")       # comma separated
    samples_distributed = Column(Text, default="")    # comma separated
    sentiment = Column(String(20), default="Neutral")  # Positive / Neutral / Negative
    outcomes = Column(Text, default="")
    follow_up_actions = Column(Text, default="")

    created_at = Column(DateTime, default=datetime.utcnow)

    hcp = relationship("HCP", back_populates="interactions")
