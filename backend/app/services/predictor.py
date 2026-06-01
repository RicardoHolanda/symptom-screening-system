import joblib
import logging
from app.core.config import MODEL_PATH

logger = logging.getLogger(__name__)

model = None

RESPONSE_MAP = {
    0: {
        "classificacao": "Urgência Baixa",
        "cor": "#28a745",
        "recomendacao": (
            "Mantenha-se hidratado e observe os sintomas."
        )
    },
    1: {
        "classificacao": "Urgência Média",
        "cor": "#ffc107",
        "recomendacao": (
            "Considere procurar uma UBS."
        )
    },
    2: {
        "classificacao": "Urgência Alta",
        "cor": "#dc3545",
        "recomendacao": (
            "Procure atendimento médico imediatamente."
        )
    }
}


def load_model():
    global model

    logger.info("Carregando modelo...")

    model = joblib.load(MODEL_PATH)

    logger.info("Modelo carregado com sucesso.")


def predict(features: list):

    if model is None:
        raise RuntimeError("Modelo não carregado.")

    prediction = int(model.predict([features])[0])

    if prediction not in RESPONSE_MAP:
        raise ValueError("Predição inválida.")

    return {
        "status": "sucesso",
        "resultado": RESPONSE_MAP[prediction],
        "disclaimer": (
            "Este sistema é apenas educacional "
            "e não substitui avaliação médica."
        )
    }