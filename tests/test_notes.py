import os

os.environ["DATABASE_URL"] = "sqlite:///./test_notes.db"

import pytest
from fastapi.testclient import TestClient

from app.database import Base, engine
from app.main import app


@pytest.fixture()
def client():
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    return TestClient(app)


def test_health(client):
    assert client.get("/health").json() == {"status": "ok"}


def test_create_and_get_note(client):
    r = client.post("/notes", json={"title": "First", "content": "hello"})
    assert r.status_code == 201
    note_id = r.json()["id"]
    r = client.get(f"/notes/{note_id}")
    assert r.status_code == 200
    assert r.json()["title"] == "First"


def test_list_notes(client):
    client.post("/notes", json={"title": "A"})
    client.post("/notes", json={"title": "B"})
    r = client.get("/notes")
    assert [n["title"] for n in r.json()] == ["A", "B"]


def test_update_note_only_changes_sent_fields(client):
    note_id = client.post("/notes", json={"title": "Old", "content": "keep"}).json()["id"]
    r = client.patch(f"/notes/{note_id}", json={"title": "New"})
    assert r.json() == {"id": note_id, "title": "New", "content": "keep"}


def test_delete_note(client):
    note_id = client.post("/notes", json={"title": "Gone"}).json()["id"]
    assert client.delete(f"/notes/{note_id}").status_code == 204
    assert client.get(f"/notes/{note_id}").status_code == 404


def test_missing_note_returns_404(client):
    assert client.get("/notes/999").status_code == 404


def test_empty_title_is_rejected(client):
    assert client.post("/notes", json={"title": ""}).status_code == 422
