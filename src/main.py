"""ShopCoffee — coffee shop ordering + POS + loyalty + AI recommender."""
import os
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from src.models import OrderCreate, RecommendRequest
from src.recommender import MENU, recommend

app = FastAPI(title="ShopCoffee API", version="1.0.0",
              description="Coffee shop ordering, POS, loyalty and local-heuristic AI drink recommender.")
ORDERS: list[dict] = []
LOYALTY: dict[str, int] = {}  # customer -> points (10 pts per 100 BDT)

@app.get("/health")
def health():
    return {"status": "ok", "service": "shopcoffee"}

@app.get("/")
def root():
    return {"service": "ShopCoffee", "docs": "/docs", "menu": "/menu", "ui": "/ui/"}

@app.get("/menu")
def menu():
    return {"items": MENU, "count": len(MENU)}

@app.get("/menu/{item_id}")
def menu_item(item_id: int):
    for item in MENU:
        if item["id"] == item_id:
            return item
    raise HTTPException(404, "Menu item not found")

@app.post("/order", status_code=201)
def create_order(order: OrderCreate):
    total = 0
    lines = []
    for line in order.items:
        item = next((m for m in MENU if m["id"] == line.item_id), None)
        if not item:
            raise HTTPException(400, f"Unknown item_id {line.item_id}")
        total += item["price_bdt"] * line.qty
        lines.append({"name": item["name"], "qty": line.qty, "price_bdt": item["price_bdt"]})
    points = (total // 100) * 10
    LOYALTY[order.customer] = LOYALTY.get(order.customer, 0) + points
    record = {"id": len(ORDERS) + 1, "customer": order.customer, "lines": lines,
              "total_bdt": total, "points_earned": points, "note": order.note, "status": "confirmed"}
    ORDERS.append(record)
    return record

@app.get("/orders")
def list_orders():
    return {"orders": ORDERS, "count": len(ORDERS)}

@app.get("/orders/{order_id}")
def get_order(order_id: int):
    for o in ORDERS:
        if o["id"] == order_id:
            return o
    raise HTTPException(404, "Order not found")

@app.post("/recommend")
def recommend_drink(req: RecommendRequest):
    return {"recommendations": recommend(req.taste, req.time_of_day, req.milk, req.budget_bdt),
            "engine": "local-heuristic",
            "llm": "openai" if os.getenv("OPENAI_API_KEY") else "disabled (no key — heuristic used)"}

@app.get("/loyalty/{customer}")
def loyalty(customer: str):
    pts = LOYALTY.get(customer, 0)
    return {"customer": customer, "points": pts, "tier": "Gold" if pts >= 200 else "Silver" if pts >= 100 else "Bronze",
            "next_reward_at": 200 if pts < 200 else None}

if os.path.isdir("static"):
    app.mount("/ui", StaticFiles(directory="static", html=True), name="ui")
