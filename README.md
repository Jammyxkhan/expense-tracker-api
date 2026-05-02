# Expense Tracker API
Full CRUD REST API with SQLite database to manage personal expenses.
## Tech Stack
- Python, FastAPI, SQLAlchemy, SQLite
## Setup
```
pip install fastapi uvicorn sqlalchemy
uvicorn main:app --reload
```
## API Endpoints
- POST /expenses — Add new expense
- GET /expenses — Get all expenses
- GET /expenses?category=food — Filter by category
- GET /expenses/summary — Total + breakdown by category
- DELETE /expenses/{id} — Delete an expense
