from pydantic import BaseModel, EmailStr, ConfigDict
from datetime import datetime
from typing import Optional, List

# ---- Event ----
class EventBase(BaseModel):
    title: str
    description: Optional[str] = None
    date: datetime          # ISO format: 2025-09-30T18:00:00
    location: str

class EventCreate(EventBase):
    pass  # flyer is handled as File upload, not in JSON

class EventOut(EventBase):
    model_config = ConfigDict(from_attributes=True)
    id: int
    flyer: Optional[str] = None

# ---- RSVP ----
from pydantic import BaseModel

class RSVPCreate(BaseModel):
    name: str
    email: str



class RSVPBase(BaseModel):
    name: str
    email: EmailStr

class RSVPCreate(RSVPBase):
    pass

class RSVPOut(RSVPBase):
    model_config = ConfigDict(from_attributes=True)
    id: int
    event_id: int

# ---- Collections ----
class EventList(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    events: List[EventOut]

class RSVPList(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    rsvps: List[RSVPOut]
