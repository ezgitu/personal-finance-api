from datetime import datetime
from typing import List, Optional
import sqlite3

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

DB_NAME = "finance_api.db"

app = FastAPI(title="Personal Finance API", version="1.0.0")


class ExpenseCreate(BaseModel):
    category: str = Field(..., min_length=2, max_length=50)
    amount: float = Field(..., gt=0)
    note: Optional[str] = Field(default="")
    expense_date: str = Field(..., description="Format: YYYY-MM-DD")


class IncomeCreate(BaseModel):
    source: str = Field(..., min_length=2, max_length=50)
    amount: float = Field(..., gt=0)
    income_date: str = Field(..., description="Format: YYYY-MM-DD")


class RiskInput(BaseModel):
    monthly_income: float = Field(..., gt=0)
    monthly_expense: float = Field(..., ge=0)
    savings: float = Field(..., ge=0)
    debt: float = Field(..., ge=0)


class ExpenseResponse(BaseModel):
    id: int
    category: str
    amount: float
    note: str
    expense_date: str


class IncomeResponse(BaseModel):
    id: int
    source: str
    amount: float
    income_date: str


def get_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            category TEXT NOT NULL,
            amount REAL NOT NULL,
            note TEXT,
            expense_date TEXT NOT NULL,
            created_at TEXT NOT NULL
        )
        """
    )

    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS incomes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            source TEXT NOT NULL,
            amount REAL NOT NULL,
            income_date TEXT NOT NULL,
            created_at TEXT NOT NULL
        )
        """
    )

    conn.commit()
    conn.close()


@app.on_event("startup")
def startup_event():
    init_db()


@app.get("/")
def root():
    return {"message": "Personal Finance API is running."}


@app.post("/expenses", response_model=ExpenseResponse)
def add_expense(expense: ExpenseCreate):
    try:
        datetime.strptime(expense.expense_date, "%Y-%m-%d")
    except ValueError:
        raise HTTPException(status_code=400, detail="expense_date must be YYYY-MM-DD")

    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        """
        INSERT INTO expenses (category, amount, note, expense_date, created_at)
        VALUES (?, ?, ?, ?, ?)
        """,
        (
            expense.category,
            expense.amount,
            expense.note,
            expense.expense_date,
            datetime.now().isoformat(),
        ),
    )
    conn.commit()
    expense_id = cur.lastrowid
    conn.close()

    return ExpenseResponse(
        id=expense_id,
        category=expense.category,
        amount=expense.amount,
        note=expense.note or "",
        expense_date=expense.expense_date,
    )


@app.get("/expenses", response_model=List[ExpenseResponse])
def list_expenses():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT id, category, amount, note, expense_date FROM expenses ORDER BY expense_date DESC")
    rows = cur.fetchall()
    conn.close()

    return [ExpenseResponse(**dict(row)) for row in rows]


@app.post("/income", response_model=IncomeResponse)
def add_income(income: IncomeCreate):
    try:
        datetime.strptime(income.income_date, "%Y-%m-%d")
    except ValueError:
        raise HTTPException(status_code=400, detail="income_date must be YYYY-MM-DD")

    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        """
        INSERT INTO incomes (source, amount, income_date, created_at)
        VALUES (?, ?, ?, ?)
        """,
        (
            income.source,
            income.amount,
            income.income_date,
            datetime.now().isoformat(),
        ),
    )
    conn.commit()
    income_id = cur.lastrowid
    conn.close()

    return IncomeResponse(
        id=income_id,
        source=income.source,
        amount=income.amount,
        income_date=income.income_date,
    )


@app.get("/income", response_model=List[IncomeResponse])
def list_income():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT id, source, amount, income_date FROM incomes ORDER BY income_date DESC")
    rows = cur.fetchall()
    conn.close()

    return [IncomeResponse(**dict(row)) for row in rows]


@app.get("/summary")
def get_summary():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT COALESCE(SUM(amount), 0) AS total_expense FROM expenses")
    total_expense = cur.fetchone()["total_expense"]

    cur.execute("SELECT COALESCE(SUM(amount), 0) AS total_income FROM incomes")
    total_income = cur.fetchone()["total_income"]

    conn.close()

    balance = total_income - total_expense

    return {
        "total_income": round(total_income, 2),
        "total_expense": round(total_expense, 2),
        "balance": round(balance, 2),
    }


@app.post("/risk-score")
def calculate_risk_score(data: RiskInput):
    expense_ratio = data.monthly_expense / data.monthly_income
    debt_ratio = data.debt / data.monthly_income
    savings_ratio = data.savings / data.monthly_income

    score = (expense_ratio * 45) + (debt_ratio * 40) - (savings_ratio * 25)
    score = max(0, min(100, score * 100 / 85))
    score = round(score, 2)

    if score < 35:
        risk_level = "Low Risk"
    elif score < 65:
        risk_level = "Medium Risk"
    else:
        risk_level = "High Risk"

    return {
        "risk_score": score,
        "risk_level": risk_level,
    }

