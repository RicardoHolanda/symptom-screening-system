from fastapi import APIRouter, HTTPException

from app.schemas.symptoms import SymptomInput
from app.services.predictor import predict

router = APIRouter()


@router.post("/api/v1/triagem")
def realizar_triagem(sintomas: SymptomInput):

    try:

        features = [
            sintomas.febre,
            sintomas.tosse,
            sintomas.dor_cabeca,
            sintomas.falta_ar,
            sintomas.dor_garganta
        ]

        return predict(features)

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )