from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent

MODEL_PATH = (
    BASE_DIR /
    "ml" /
    "artifacts" /
    "triagem_model_v1.joblib"
)

API_TITLE = "API de Triagem de Sintomas"
API_VERSION = "1.0.0"

ALLOWED_ORIGINS = [
    "http://localhost:3000",
]