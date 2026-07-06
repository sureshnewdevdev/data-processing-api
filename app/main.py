from fastapi import FastAPI

from app.database import Base, engine
from app.routers import health, records

# NOTE: For a production system, replace this with Alembic migrations.
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Data Processing API", version="1.0.0")


@app.get("/")
def root():
    return {"message": "Data Processing API", "docs": "/docs", "health": "/health"}


app.include_router(health.router)
app.include_router(records.router)
