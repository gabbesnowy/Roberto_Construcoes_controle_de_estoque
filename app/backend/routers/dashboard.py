from fastapi import APIRouter, Depends, HTTPException, Response, status
from sqlalchemy.orm import Session

from app.backend.database import get_db
from app.backend.models import Administradores
# from app.backend.schemas import () amanhã faço isso
