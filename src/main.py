import os
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from src.apis.persona_router import router as persona_router
from src.services.database import init_database


@asynccontextmanager
async def lifespan(_: FastAPI):
    init_database()
    yield


app = FastAPI(title="Personas API", version="0.1.0", lifespan=lifespan)

default_cors = "https://frontend-web-s6au.onrender.com,http://localhost:4200"
cors_origins = [
    origin.strip()
    for origin in os.getenv("CORS_ORIGINS", default_cors).split(",")
    if origin.strip()
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(persona_router)


@app.get("/")
def read_root():
    return {"message": "Practica API - CRUD Personas con Firestore"}
