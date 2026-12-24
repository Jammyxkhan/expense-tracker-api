from datetime import datetime, timezone
from typing import Optional

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from sqlalchemy import Column, DateTime, Float, Integer, String, create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

app = FastAPI(title="Expense Tracker API")

# Database setup — creates expenses.db automatically
engine = create_engine("sqlite:///expenses.db", connect_args={"check_same_thread": False})
Base = declarative_base()
Session = sessionmaker(bind=engine)


class ExpenseDB(Base):
    __tablename__ = "expenses"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String)
    amount = Column(Float)
    category = Column(String)
    date = Column(DateTime, default=lambda: datetime.now(timezone.utc))


Base.metadata.create_all(engine)  # create table


class ExpenseCreate(BaseModel):
    title: str
    amount: float
    category: str  # food, travel, study, misc


@app.get("/")
def root():
    return {"message": "Expense Tracker API is running!"}


@app.post("/expenses")
def add_expense(expense: ExpenseCreate):
    db = Session()
    e = ExpenseDB(**expense.model_dump())
    db.add(e)
    db.commit()
    db.refresh(e)
    db.close()
    return {"id": e.id, "message": "Expense added!", **expense.model_dump()}


@app.get("/expenses")
def get_all_expenses(category: Optional[str] = None):
    db = Session()
    q = db.query(ExpenseDB)
    if category:
        q = q.filter(ExpenseDB.category == category)
    expenses = q.all()
    db.close()
    return [
        {"id": e.id, "title": e.title, "amount": e.amount, "category": e.category}
        for e in expenses
    ]


@app.get("/expenses/summary")
def get_summary():
    db = Session()
    expenses = db.query(ExpenseDB).all()
    total = sum(e.amount for e in expenses)
    by_cat = {}
    for e in expenses:
        by_cat[e.category] = by_cat.get(e.category, 0) + e.amount
    db.close()
    return {
        "total_spent": round(total, 2),
        "by_category": by_cat,
        "total_entries": len(expenses),
    }


@app.delete("/expenses/{expense_id}")
def delete_expense(expense_id: int):
    db = Session()
    e = db.query(ExpenseDB).filter(ExpenseDB.id == expense_id).first()
    if not e:
        raise HTTPException(status_code=404, detail="Expense not found")
    db.delete(e)
    db.commit()
    db.close()
    return {"message": f"Expense {expense_id} deleted"}
