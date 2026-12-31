from app.db.models import User
from app.services import history_service, rag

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


def test_protected_routes(client, db):
    assert client.get("/history").status_code == 401
    assert client.get("/auth/me", headers={"Authorization": "Bearer x"}).status_code == 401
    headers = login(client)
    db.query(User).update({"is_active": False})
    db.commit()
    assert client.get("/auth/me", headers=headers).status_code == 403


def test_query_history_isolation_and_pagination(client):
    alice, bob = login(client), login(client, "b@example.com")
    ids = [client.post("/query", json={"question": f"question {i}"}, headers=alice).json()["id"] for i in range(3)]
    page = client.get("/history?skip=1&limit=1", headers=alice).json()
    assert [item["id"] for item in page] == [ids[1]]
    assert client.get(f"/history/{ids[0]}", headers=alice).status_code == 200
    assert client.get(f"/history/{ids[0]}", headers=bob).status_code == 404
    assert client.get("/history", headers=bob).json() == []


def test_persistence(client, session_factory):
    saved = client.post("/query", json={"question": "Is it saved?"}, headers=login(client)).json()
    with session_factory() as new_session:
        user_id = new_session.query(User).one().id
        assert history_service.get_for_user(new_session, user_id, saved["id"]).question == "Is it saved?"


def test_query_failure_returns_503(client, monkeypatch):
    def fail(question):
        raise RuntimeError("LLM down")

    monkeypatch.setattr(rag, "answer_question", fail)
    response = client.post("/query", json={"question": "Hello?"}, headers=login(client))
    assert response.status_code == 503
