from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List, Optional

from .. import models, schemas
from ..database import get_db

router = APIRouter(prefix="/api/hcps", tags=["HCPs"])


@router.get("/", response_model=List[schemas.HCPOut])
def list_hcps(search: Optional[str] = None, db: Session = Depends(get_db)):
    """List all HCPs, or search by name using ?search=xyz"""
    query = db.query(models.HCP)
    if search:
        query = query.filter(models.HCP.name.ilike(f"%{search}%"))
    return query.all()
