# Expense Tracker API

A REST API to manage personal expenses, built with **FastAPI**,
**SQLAlchemy** and **SQLite**. Expenses are stored in a local SQLite
database (`expenses.db`, created automatically on first run) and can be
filtered by category and summarised by total and category breakdown.

## Tech stack

Python · FastAPI · SQLAlchemy · SQLite · Pydantic · Uvicorn

## Setup and run

```bash
git clone https://github.com/Jammyxkhan/expense-tracker-api.git
cd expense-tracker-api
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload
```

Then open the interactive docs at http://127.0.0.1:8000/docs

## API endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Health check |
| POST | `/expenses` | Add a new expense |
| GET | `/expenses` | List all expenses; optional `?category=food` filter |
| GET | `/expenses/summary` | Total spent, breakdown by category, entry count |
| DELETE | `/expenses/{id}` | Delete an expense by id (404 if not found) |

## Example requests

Add an expense:

```bash
curl -X POST http://127.0.0.1:8000/expenses \
  -H "Content-Type: application/json" \
  -d '{"title": "Lunch", "amount": 250.0, "category": "food"}'
```

Example response:

```json
{
  "id": 1,
  "message": "Expense added!",
  "title": "Lunch",
  "amount": 250.0,
  "category": "food"
}
```

List food expenses only:

```bash
curl "http://127.0.0.1:8000/expenses?category=food"
```

Get the summary:

```bash
curl http://127.0.0.1:8000/expenses/summary
```

Example response:

```json
{
  "total_spent": 250.0,
  "by_category": {"food": 250.0},
  "total_entries": 1
}
```

Delete an expense:

```bash
curl -X DELETE http://127.0.0.1:8000/expenses/1
```
