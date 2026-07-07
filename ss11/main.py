from fastapi import FastAPI, Depends, HTTPException, Request, status
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from datetime import datetime

from database import engine, base, get_db
from models import ParkingSlot
from schemas import ParkingSlotCreate

base.metadata.create_all(bind=engine)

app = FastAPI()
