from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_read_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "LLM Analysis Quiz Solver Ready"}

def test_run_quiz_invalid_secret():
    response = client.post("/run", json={
        "email": "test@example.com",
        "secret": "wrong-secret",
        "url": "http://example.com"
    })
    assert response.status_code == 403
    assert response.json() == {"detail": "Invalid secret"}

def test_run_quiz_valid():
    # This test just checks if the endpoint accepts the request.
    # It does NOT verify the background task execution (which is harder to test in unit tests).
    response = client.post("/run", json={
        "email": "dcs210504@gmail.com",
        "secret": "nyan-cat-secret",
        "url": "https://tds-llm-analysis.s-anand.net/demo"
    })
    assert response.status_code == 200
    assert response.json() == {"message": "Quiz started", "status": "processing"}
