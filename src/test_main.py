from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def test_road():
    response = client.post(
        "/auth/login",
        json={"email": "gustavo@teste.com", "senha": "xxxxxxxxxxxx"},
    )

    print(response.status_code)
    print(response.json())

    assert response.status_code == 200
