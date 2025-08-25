# 🎉 Event RSVP System

A backend API built with **FastAPI + SQLAlchemy + PostgreSQL** that allows users to:

- Create events
- View events
- RSVP to an event
- View RSVPs for a specific event

---

## 🚀 Tech Stack

- **FastAPI** (Web framework)
- **SQLAlchemy ORM** (Database modeling)
- **Alembic** (Migrations)
- **PostgreSQL** (Database)
- **Pydantic** (Data validation)
- **Uvicorn** (ASGI server)

---

## 📂 Project Structure

app/
├── main.py # FastAPI entry
├── database.py # DB connection
├── dependencies.py # DB session
├── models.py # SQLAlchemy models
├── schemas.py # Pydantic schemas
└── routers/ # API endpoints
├── events.py
└── rsvps.py

---

## ⚙️ Setup Instructions

### 1. Clone Repo

```bash
git clone https://github.com/<your-username>/event-rsvp.git
cd event-rsvp

2. Setup Virtual Environment
python -m venv myenv
myenv\Scripts\activate   # Windows
source myenv/bin/activate # Mac/Linux

3. Install Dependencies
pip install -r requirements.txt

4. Configure Database

Create a .env file:

DATABASE_URL=postgresql+psycopg2://postgres:yourpassword@localhost:5432/event_rsvp

5. Run Migrations
alembic upgrade head

6. Start Server
uvicorn app.main:app --reload

📮 API Endpoints

POST /events/ → Create event

GET /events/ → List all events

POST /events/{id}/rsvp → RSVP to event

GET /events/{id}/rsvps → List RSVPs for an event

Test using Postman or directly at http://127.0.0.1:8000/docs.

```
