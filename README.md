# 💰 Personal Finance API

## 🚀 Overview

This project is a **RESTful API** built with **FastAPI** for managing personal finance data.
It allows users to track income and expenses, generate financial summaries, and calculate risk scores based on financial behavior.

---

## ⚡ Features

* ➕ Add expense records
* ➕ Add income records
* 📄 Retrieve all expenses and income
* 📊 Generate financial summary (income, expense, balance)
* 🧠 Calculate financial risk score
* 🗄️ Store data using SQLite
* ✅ Request validation with Pydantic

---

## 🛠️ Technologies Used

* **Python**
* **FastAPI**
* **SQLite**
* **Pydantic**
* **Uvicorn**

---

## 📁 Project Structure

```bash
personal-finance-api/
│
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## ⚙️ Installation

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the API

```bash
python -m uvicorn main:app --reload
```

---

## 🌐 API Documentation

After running the project, open:

```text
http://127.0.0.1:8000/docs
```

You can test all endpoints directly from this interface.

---

## 🔗 API Endpoints

* `GET /` → Health check
* `POST /expenses` → Add expense
* `GET /expenses` → List expenses
* `POST /income` → Add income
* `GET /income` → List income
* `GET /summary` → Financial summary
* `POST /risk-score` → Calculate risk score

---

## 📥 Example Request (Expense)

```json
{
  "category": "Market",
  "amount": 850,
  "note": "Weekly shopping",
  "expense_date": "2026-03-29"
}
```

---

## 📥 Example Request (Risk Score)

```json
{
  "monthly_income": 25000,
  "monthly_expense": 17000,
  "savings": 3000,
  "debt": 5000
}
```

---

## 🎯 Project Purpose

This project demonstrates:

* Backend development with FastAPI
* RESTful API design
* Data validation and structuring
* Database integration
* Financial data processing

---

## 💼 CV Description

Developed a RESTful Personal Finance API using FastAPI, SQLite, and Pydantic.
Implemented endpoints for expense and income tracking, financial summary generation, and risk score calculation.

---

## 👩‍💻 Author

Ezgi
