import sys, os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_notes_flow():
    payload = {"session_id":"s1","message":"I need notes on the water cycle"}
    r = client.post("/orchestrate", json=payload)
    assert r.status_code == 200
    data = r.json()
    assert data["tool"] == "note_maker"
    assert "response" in data

def test_flashcards_flow():
    payload = {"session_id":"s2","message":"Make 5 flashcards on photosynthesis"}
    r = client.post("/orchestrate", json=payload)
    assert r.status_code == 200
    data = r.json()
    assert data["tool"] in ["flashcard","none"]
