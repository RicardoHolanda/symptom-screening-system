import logging
from pathlib import Path

import joblib
import numpy as np
import pandas as pd

from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split

logging.basicConfig(level=logging.INFO)

logger = logging.getLogger(__name__)

BASE_DIR = Path(__file__).resolve().parent

MODEL_OUTPUT = (
    BASE_DIR /
    "artifacts" /
    "triagem_model_v1.joblib"
)

logger.info("Gerando dados sintéticos...")

np.random.seed(42)

data_size = 1000

df = pd.DataFrame({
    "febre": np.random.randint(0, 2, data_size),
    "tosse": np.random.randint(0, 2, data_size),
    "dor_cabeca": np.random.randint(0, 2, data_size),
    "falta_ar": np.random.randint(0, 2, data_size),
    "dor_garganta": np.random.randint(0, 2, data_size),
})

df["urgencia"] = np.select(
    [
        (df["falta_ar"] == 1),
        (
            (df["febre"] == 1) &
            (df["tosse"] == 1)
        )
    ],
    [2, 1],
    default=0
)

X = df.drop(columns=["urgencia"])
y = df["urgencia"]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

model = DecisionTreeClassifier(
    criterion="entropy",
    max_depth=5,
    random_state=42
)

logger.info("Treinando modelo...")

model.fit(X_train, y_train)

accuracy = model.score(X_test, y_test)

logger.info(
    f"Acurácia do modelo: {accuracy:.2%}"
)

MODEL_OUTPUT.parent.mkdir(
    parents=True,
    exist_ok=True
)

joblib.dump(model, MODEL_OUTPUT)

logger.info(
    f"Modelo salvo em: {MODEL_OUTPUT}"
)