from fastapi.testclient import TestClient

import main


client = TestClient(main.app)


def test_health_endpoint():
    response = client.get("/api/health")

    assert response.status_code == 200
    assert response.json()["status"] == "online"


def test_create_recipe_returns_generated_recipe(monkeypatch):
    monkeypatch.setattr(
        main,
        "generate_recipe",
        lambda **kwargs: {
            "nome": "Frango com arroz",
            "tempo_preparo": 25,
            "dificuldade": "fácil",
            "ingredientes": ["frango", "arroz"],
            "modo_preparo": ["Cozinhar os ingredientes."],
        },
    )

    response = client.post(
        "/api/recipes",
        json={
            "ingredients": ["frango", "arroz"],
            "meal": "almoço",
            "difficulty": "fácil",
            "max_time": 30,
        },
    )

    assert response.status_code == 200
    assert response.json()["recipe"]["nome"] == "Frango com arroz"


def test_create_recipe_rejects_empty_ingredients():
    response = client.post(
        "/api/recipes",
        json={
            "ingredients": [],
            "meal": "almoço",
            "difficulty": "fácil",
            "max_time": 30,
        },
    )

    assert response.status_code == 422
