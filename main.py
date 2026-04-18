
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from sqlalchemy import create_engine, Column, Integer, String, DateTime
from sqlalchemy.orm import sessionmaker, declarative_base
from datetime import datetime
import psycopg2



app = FastAPI()

# 📁 DB
DATABASE_URL = "sqlite:///./database.db"
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()


conn = psycopg2.connect(

    dbname = 'Nails_By_Maira',
    user = 'postgres',
    password = 'admin',
    host = 'localhost',
    port = 5432,
)
class Booking(Base):
    __tablename__ = "bookings"

    id = Column(Integer, primary_key=True)
    name = Column(String)
    phone = Column(String)
    service = Column(String)
    master = Column(String)

    start_time = Column(DateTime)   # начало
    end_time = Column(DateTime)     # конец

    date_submitted = Column(DateTime, default=datetime.utcnow)

Base.metadata.create_all(bind=engine)





@app.get("/api/bookings")
def get_bookings():
    db = SessionLocal()
    return db.query(Booking).all()


@app.post("/api/bookings")
def create_booking(data: dict):
    db = SessionLocal()

    booking = Booking(**data)
    db.add(booking)
    db.commit()
    db.refresh(booking)

    return {"id": booking.id}


@app.delete("/api/bookings/{booking_id}")
def delete_booking(booking_id: int):
    db = SessionLocal()

    booking = db.query(Booking).filter(Booking.id == booking_id).first()
    if not booking:
        raise HTTPException(status_code=404)

    db.delete(booking)
    db.commit()

    return {"success": True}

@app.put("/api/bookings/{booking_id}")
def update_booking(booking_id: int, data: dict):
    db = SessionLocal()

    booking = db.query(Booking).filter(Booking.id == booking_id).first()
    if not booking:
        raise HTTPException(status_code=404)

    for key, value in data.items():
        setattr(booking, key, value)

    db.commit()

    return {"success": True}