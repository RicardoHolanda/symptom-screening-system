from pydantic import BaseModel, Field

class SymptomInput(BaseModel):
    febre: int = Field(ge=0, le=1)
    tosse: int = Field(ge=0, le=1)
    dor_cabeca: int = Field(ge=0, le=1)
    falta_ar: int = Field(ge=0, le=1)
    dor_garganta: int = Field(ge=0, le=1)