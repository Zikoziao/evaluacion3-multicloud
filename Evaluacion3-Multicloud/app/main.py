from fastapi import FastAPI
import os

app = FastAPI(title="PoC Multicloud")
DB_HOST = os.getenv("DB_HOST", "supabase-db-conectado")

@app.get("/")
def read_root():
    return {"status": "OK", "db_connection": DB_HOST, "mensaje": "Alta Disponibilidad Activa"}

@app.get("/health")
def health():
    return {"status": "healthy"}