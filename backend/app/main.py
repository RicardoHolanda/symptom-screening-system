from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.triagem import router
from app.core.config import (
    API_TITLE,
    API_VERSION,
    ALLOWED_ORIGINS
)

from app.services.predictor import load_model

app = FastAPI(
    title=API_TITLE,
    version=API_VERSION
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
def startup_event():
    load_model()


@app.get("/")
def health_check():
    return {
        "status": "online",
        "api": API_TITLE,
        "version": API_VERSION
    }


app.include_router(router)