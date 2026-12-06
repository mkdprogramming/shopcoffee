# ☕ ShopCoffee

![Python](https://img.shields.io/badge/Python-3.12-blue) ![FastAPI](https://img.shields.io/badge/FastAPI-0.110+-009688) ![Docker](https://img.shields.io/badge/Docker-ready-2496ED) ![GitHub Actions](https://img.shields.io/badge/CI-GitHub%20Actions-2088FF) ![License: MIT](https://img.shields.io/badge/License-MIT-green)

Coffee shop ordering + POS, with a loyalty programme and a local-heuristic **AI drink recommender** (taste + time of day + budget). No API key needed — an optional `OPENAI_API_KEY` hook is documented for a future LLM upgrade.

## What it does
- Browse the menu, place an order, get a total in BDT and loyalty points (10 pts per ৳100).
- `POST /recommend` scores drinks by taste match, time-of-day fit, milk preference and budget.
- Loyalty tiers: Bronze < 100 pts, Silver ≥ 100, Gold ≥ 200.
- Static HTML menu / order page at `/ui/` (served by FastAPI).

## Features
- [x] Menu API + seed menu of 6 drinks
- [x] Order creation with validation and totals
- [x] Loyalty points + tiers
- [x] AI recommender (local heuristic, labelled as such)
- [x] Static storefront page, Docker + CI

## Architecture
```
Browser /ui/  ──▶  FastAPI (src/main.py)  ──▶  recommender.py (scoring)
                                            └─▶  in-memory ORDERS / LOYALTY stores
```
In-memory stores keep the demo simple and dependency-free; swap in SQLite/Postgres by replacing the two dicts in `src/main.py`.

## Tech Stack
| Layer | Choice |
|---|---|
| API | FastAPI + Pydantic |
| Recommender | Local heuristic (rule-based scoring) |
| Frontend | Static HTML/JS (`static/index.html`) |
| Tests | pytest + FastAPI TestClient |
| DevOps | Docker, docker-compose, GitHub Actions |

## Quickstart
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
uvicorn src.main:app --reload   # http://localhost:8000  ·  docs at /docs  ·  UI at /ui/
pytest -q
```

## Docker
```bash
docker build -t shopcoffee .
docker run -p 8000:8000 shopcoffee
# or: docker compose up --build
```

## API Endpoints
| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Health check |
| GET | `/menu` | List drinks |
| GET | `/menu/{id}` | One drink |
| POST | `/order` | Create order, earn points |
| GET | `/orders`, `/orders/{id}` | List / get orders |
| POST | `/recommend` | AI drink recommendations |
| GET | `/loyalty/{customer}` | Points + tier |

## Project Structure
```
shopcoffee/
├── src/main.py src/models.py src/recommender.py
├── static/index.html
├── tests/test_main.py
├── Dockerfile docker-compose.yml .github/workflows/ci.yml
├── requirements.txt .env.example
└── README.md LICENSE
```

## Roadmap
- [ ] SQLite persistence + admin dashboard
- [ ] Stripe/bKash payment hook
- [ ] Optional OpenAI recommender behind `OPENAI_API_KEY`

## License
MIT — see `LICENSE`.

---

Built by Md Muktadir Rahman — AI Software Engineer | DevOps
