import pytest
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_validate_rule_success():
    # 1. ARRANGE (Подготовка)
    payload = {"rule_name": "gate_length", "min_value": 0.014, "max_value": 0.022}

    # 2. ACT (Действие)
    response = client.post("/validate-rule", json=payload)

    # 3. ASSERT (Проверка)
    assert response.status_code == 200
    assert response.json()["status"] == "success"


def test_validate_rule_bad_request():
    # 1. ARRANGE (Мин. стойност е по-голяма от макс. стойност)
    payload = {"rule_name": "error_rule", "min_value": 5.0, "max_value": 2.0}

    # 2. ACT
    response = client.post("/validate-rule", json=payload)

    # 3. ASSERT
    assert response.status_code == 400
    assert "min_value must be less than max_value" in response.json()["detail"]
