from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health_check():

    response = client.get("/")

    assert response.status_code == 200


def test_triagem():

    payload = {
        "febre": 1,
        "tosse": 1,
        "dor_cabeca": 0,
        "falta_ar": 0,
        "dor_garganta": 1
    }

    response = client.post(
        "/api/v1/triagem",
        json=payload
    )

    assert response.status_code == 200

    data = response.json()

    assert data["status"] == "sucesso"