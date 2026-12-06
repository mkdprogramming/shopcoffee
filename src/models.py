"""Pydantic models for ShopCoffee."""
from pydantic import BaseModel, Field

class OrderItem(BaseModel):
    item_id: int
    qty: int = Field(ge=1, le=20)

class OrderCreate(BaseModel):
    customer: str = Field(min_length=1, max_length=80)
    items: list[OrderItem]
    note: str = ""

class RecommendRequest(BaseModel):
    taste: str = "balanced"  # sweet | bitter | mild | strong | balanced
    time_of_day: str = "morning"  # morning | afternoon | evening
    milk: bool = False
    budget_bdt: int = 500
