from fastapi import FastAPI
from sqlalchemy import create_engine, text
import os
import socket

app = FastAPI(title="DevOps Lab API")

DATABASE_URL = os.getenv("DATABASE_URL", None)

@app.get("/")
def root():
    return {"message": "DevOps Lab funcionando!"}

@app.get("/health")
def health():
    # Testa conexão com banco se DATABASE_URL existir
    db_status = "not configured"
    if DATABASE_URL:
        try:
            engine = create_engine(DATABASE_URL)
            with engine.connect() as conn:
                conn.execute(text("SELECT 1"))
            db_status = "connected"
        except Exception as e:
            db_status = f"error: {str(e)}"

    return {
        "status": "healthy",
        "hostname": socket.gethostname(),
        "environment": os.getenv("ENVIRONMENT", "local"),
        "database": db_status
    }

@app.get("/info")
def info():
    return {
        "app": "devops-lab",
        "version": "1.0.0",
        "description": "Projeto prático de DevOps"
    }