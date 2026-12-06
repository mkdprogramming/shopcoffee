"""Local-heuristic AI drink recommender (no API key needed).

Scores each menu item by taste match, time-of-day fit, milk preference
and budget. An optional OPENAI_API_KEY hook is documented in README;
when unset, this heuristic is the recommender.
"""
MENU = [
    {"id": 1, "name": "Espresso", "price_bdt": 180, "taste": "strong", "caffeine": "high", "milk": False, "best_time": ["morning"]},
    {"id": 2, "name": "Cappuccino", "price_bdt": 250, "taste": "mild", "caffeine": "medium", "milk": True, "best_time": ["morning", "afternoon"]},
    {"id": 3, "name": "Caramel Latte", "price_bdt": 320, "taste": "sweet", "caffeine": "medium", "milk": True, "best_time": ["afternoon", "evening"]},
    {"id": 4, "name": "Cold Brew", "price_bdt": 300, "taste": "bitter", "caffeine": "high", "milk": False, "best_time": ["afternoon"]},
    {"id": 5, "name": "Mocha", "price_bdt": 340, "taste": "sweet", "caffeine": "medium", "milk": True, "best_time": ["evening"]},
    {"id": 6, "name": "Green Tea Latte", "price_bdt": 280, "taste": "mild", "caffeine": "low", "milk": True, "best_time": ["evening", "afternoon"]},
]

def score(item, taste, time_of_day, milk, budget):
    s = 0
    if item["taste"] == taste:
        s += 3
    elif taste == "balanced":
        s += 1
    if time_of_day in item["best_time"]:
        s += 2
    if milk == item["milk"]:
        s += 1
    if item["price_bdt"] <= budget:
        s += 1
    else:
        s -= 2
    if time_of_day == "evening" and item["caffeine"] == "low":
        s += 1
    return s

def recommend(taste="balanced", time_of_day="morning", milk=False, budget_bdt=500, top_n=3):
    ranked = sorted(MENU, key=lambda i: score(i, taste, time_of_day, milk, budget_bdt), reverse=True)
    out = []
    for item in ranked[:top_n]:
        out.append({**item, "score": score(item, taste, time_of_day, milk, budget_bdt),
                    "reason": f"Matches {taste} taste, good for {time_of_day}, within budget."})
    return out
