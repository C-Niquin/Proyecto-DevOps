from fastapi.testclient import TestClient

from app.main import app, hay_alerta

client = TestClient(app)


def test_salud():
    r = client.get("/salud")
    assert r.status_code == 200
    assert r.json()["estado"] == "ok"


def test_temperatura_normal_no_alerta():
    assert hay_alerta(37.5) is False


def test_temperatura_alta_alerta():
    assert hay_alerta(39.0) is True


def test_temperatura_baja_alerta():
    assert hay_alerta(35.0) is True
