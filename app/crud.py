from sqlalchemy.orm import Session
from sqlalchemy import select
from . import models, schemas

# ---- Events ----
def create_event(db: Session, data: schemas.EventCreate, flyer_path: str | None) -> models.Event:
    event = models.Event(
        title=data.title,
        description=data.description,
        date=data.date,
        location=data.location,
        flyer=flyer_path,
    )
    db.add(event)
    db.commit()
    db.refresh(event)
    return event

def list_events(db: Session) -> list[models.Event]:
    stmt = select(models.Event).order_by(models.Event.date.asc())
    return list(db.scalars(stmt))

def get_event_or_404(db: Session, event_id: int) -> models.Event | None:
    return db.get(models.Event, event_id)

# ---- RSVPs ----
def create_rsvp(db: Session, event_id: int, data: schemas.RSVPCreate) -> models.RSVP:
    rsvp = models.RSVP(
        name=data.name,
        email=data.email,
        event_id=event_id,
    )
    db.add(rsvp)
    db.commit()
    db.refresh(rsvp)
    return rsvp

def list_rsvps_for_event(db: Session, event_id: int) -> list[models.RSVP]:
    stmt = select(models.RSVP).where(models.RSVP.event_id == event_id).order_by(models.RSVP.id.desc())
    return list(db.scalars(stmt))
