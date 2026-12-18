from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_one():
  rJson ={
    "title": "Cannot log in", 
    "description": "qwerty",
    "priority": "low",
    "customer_email":"sara@example.com"
  }
  response = client.post("/tickets", json=rJson)
  assert response.status_code == 201, "status code should be 201"
  assert response.json()["id"] == 1, "id should be one"
  assert response.json()["status"] == "open","Status should be open"

def test_two():
  pass

def test_three():
  rJson ={
    "title": "CANNOT LOG IN", 
    "description": "qwerty",
    "priority": "low",
    "customer_email":"Sara@Example.com"
  }
  response = client.post("/tickets", json=rJson)
  assert response.status_code == 409, "status code should be 409"

def test_four():
  rJson ={
    "title": "CANNOT LOG IN", 
    "description": "qwerty",
    "priority": "critical",
    "customer_email":"sara"
  }
  response = client.post("/tickets", json=rJson)
  assert response.status_code == 422, "status code should be 422"

def test_five():
  response = client.get("/tickets/99")
  assert response.status_code == 404, "status code should be 404"
  response = client.get("/tickets/abc")
  assert response.status_code == 422, "status code should be 422"

def test_six():
  response = client.delete("/tickets/1")
  assert response.status_code == 409, "can only delete closed tickets."

def test_seven():
  response = client.post("/tickets/1/close")
  assert response.status_code == 200, "status code should be 200"
  response = client.post("/tickets/1/close")
  assert response.status_code == 200, "status code should be still be 200"

def test_eight():
  rJson ={
      "title": "She sells", 
      "description": "qwerty",
      "priority": "medium",
      "customer_email":"sea@shells.com"
    }
  response = client.put("/tickets/1", json=rJson)
  assert response.status_code == 409, "status code should 409"
  
def test_nine():
  rJson ={
    "title": "Cannot log in", 
    "description": "qwerty",
    "priority": "low",
    "customer_email":"sara@example.com"
  }
  response = client.post("/tickets", json=rJson)
  assert response.status_code == 201, "status code should be 201"
  assert response.json()["id"] == 2, "id should be two"

def test_ten():
  response = client.get("/tickets?status=closed")
  assert response.json() is not None, "Shoud give a ticket"

  response = client.get("/tickets?status=done")
  assert response.status_code == 422, "status code should be 422"

def test_eleven():
  headers = {"Idempotency-Key": "abc"}
  rJson ={
      "title": "Keytest1", 
      "description": "qwerty",
      "priority": "low",
      "customer_email":"sal@lye.com"
  }

  response = client.post("/tickets", json=rJson, headers=headers)
  assert response.status_code == 201, "status code should be 201"
  record = response.json()["id"]
  response = client.post("/tickets", json=rJson, headers=headers)
  assert response.status_code == 201, "status code should be 201"
  assert response.json()["id"] == record, "id should be the same"


def test_twelve():
  headers = {"Idempotency-Key": "abc"}
  rJson ={
        "title": "Keytest2", 
        "description": "qwerty",
        "priority": "low",
        "customer_email":"joh@nney.com"
  }
  
  response = client.post("/tickets", json=rJson, headers=headers)
  assert response.status_code == 422, "status code should be 422"

def test_thirteen():
  response = client.delete("/tickets/1")
  assert response.status_code == 204, "status code should be 204"

  response = client.get("/tickets/1")
  assert response.status_code == 404, "status code should be 404"