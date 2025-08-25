from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv

# Load .env early
load_dotenv()

from .routers import events, rsvps

app = FastAPI(title="Event RSVP System", version="1.0.0")

# (Optional) CORS for local testing tools
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], allow_methods=["*"], allow_headers=["*"], allow_credentials=True,
)

# Include routers
app.include_router(events.router)
app.include_router(rsvps.router)

@app.get("/")
def root():
    return {"ok": True, "message": "Event RSVP API running"}
