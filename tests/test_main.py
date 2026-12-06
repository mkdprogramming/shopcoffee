from fastapi.testclient import TestClient
from src.main import app
client = TestClient(app)

def test_health():
    assert client.get("/health").json() == {"status": "ok", "service": "shopcoffee"}

def test_menu_has_items():
    r = client.get("/menu"); assert r.status_code == 200
    assert r.json()["count"] >= 6
    assert client.get("/menu/1").json()["name"] == "Espresso"
    assert client.get("/menu/99").status_code == 404

def test_order_and_loyalty():
    r = client.post("/order", json={"customer": "Muktadir", "items": [{"item_id": 2, "qty": 2}]})
    assert r.status_code == 201
    assert r.json()["total_bdt"] == 500
    assert r.json()["points_earned"] == 50
    assert client.get("/loyalty/Muktadir").json()["points"] == 50
    assert client.get("/orders/1").status_code == 200

def test_order_bad_item():
    assert client.post("/order", json={"customer": "A", "items": [{"item_id": 99, "qty": 1}]}).status_code == 400

def test_recommend():
    r = client.post("/recommend", json={"taste": "sweet", "time_of_day": "evening", "milk": True})
    assert r.status_code == 200
    recs = r.json()["recommendations"]
    assert len(recs) == 3 and recs[0]["score"] >= recs[-1]["score"]
