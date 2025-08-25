
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app import models, schemas
from app.dependencies import get_db

router = APIRouter()

@router.post("/events/{event_id}/rsvp")
def rsvp_to_event(event_id: int, rsvp: schemas.RSVPCreate, db: Session = Depends(get_db)):
    new_rsvp = models.RSVP(event_id=event_id, name=rsvp.name, email=rsvp.email)
    db.add(new_rsvp)
    db.commit()
    db.refresh(new_rsvp)
    return new_rsvp
