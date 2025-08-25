# app/routers/events.py

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import engine, Base
from app.models import Event, RSVP
from app.schemas import EventCreate, EventOut, RSVPCreate, RSVPOut
from app.dependencies import get_db

# Create tables if they don’t exist yet
Base.metadata.create_all(bind=engine)

# Define router
router = APIRouter()


# ------------------ EVENT ENDPOINTS ------------------ #

@router.post("/events/", response_model=EventOut)
def create_event(event: EventCreate, db: Session = Depends(get_db)):
    new_event = Event(**event.dict())
    db.add(new_event)
    db.commit()
    db.refresh(new_event)
    return new_event


@router.get("/events/", response_model=list[EventOut])
def list_events(db: Session = Depends(get_db)):
    events = db.query(Event).all()
    return events


# ------------------ RSVP ENDPOINTS ------------------ #

@router.post("/events/{event_id}/rsvp", response_model=RSVPOut)
def create_rsvp(event_id: int, rsvp: RSVPCreate, db: Session = Depends(get_db)):
    event = db.query(Event).filter(Event.id == event_id).first()
    if not event:
        raise HTTPException(status_code=404, detail="Event not found")

    new_rsvp = RSVP(event_id=event_id, **rsvp.dict())
    db.add(new_rsvp)
    db.commit()
    db.refresh(new_rsvp)
    return new_rsvp


@router.get("/events/{event_id}/rsvps", response_model=list[RSVPOut])
def list_rsvps(event_id: int, db: Session = Depends(get_db)):
    event = db.query(Event).filter(Event.id == event_id).first()
    if not event:
        raise HTTPException(status_code=404, detail="Event not found")

    return db.query(RSVP).filter(RSVP.event_id == event_id).all()
