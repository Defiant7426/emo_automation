from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import text
from .core.database import SessionLocal, engine, Base
from .models import models
from . import schemas
from .api import endpoints

models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Sistema Multi-Agente para Citas EMO",
    version="1.0.0"
)

app.include_router(endpoints.router, prefix="/api/v1")

@app.get("/", tags=["General"])
def read_root():
    """Endpoint raíz de la aplicación."""
    return {"message": "Bienvenido al Sistema de Automatización de Citas EMO"}