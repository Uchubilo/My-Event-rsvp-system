# app/dependencies.py

from sqlalchemy.orm import Session
from app.database import engine
from app.database import Base
from sqlalchemy.orm import sessionmaker

# Create a SessionLocal class
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


# Dependency for getting a DB session
def get_db():
    db: Session = SessionLocal()
    try:
        yield db
    finally:
        db.close()
