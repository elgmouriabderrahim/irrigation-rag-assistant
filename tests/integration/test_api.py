PASSWORD = "secret123"


def login(client, email="a@example.com"):
    body = {"email": email, "password": PASSWORD}
    client.post("/auth/register", json=body)
    token = client.post("/auth/login", json=body).json()["access_token"]
    return {"Authorization": f"Bearer {token}"}


def test_register_and_login(client):
    body = {"email": "a@example.com", "password": PASSWORD}
    assert client.post("/auth/register", json=body).status_code == 201
    assert client.post("/auth/register", json=body).status_code == 409
    assert client.post("/auth/login", json={**body, "password": "wrongpass1"}).status_code == 401
    assert client.get("/auth/me", headers=login(client)).json()["email"] == body["email"]


