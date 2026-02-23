from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse, JSONResponse
from fastapi.encoders import jsonable_encoder
from pydantic import BaseModel
from typing import List, Optional, Dict, Any
from datetime import datetime
from pathlib import Path
import json
import os
import uvicorn

app = FastAPI(title="Budget Tracker API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# In-memory storage (replace with a database for production)
transactions = []
transaction_id_counter = 1

CATEGORIES = {
    "income": ["Salary", "Freelance", "Investment", "Gift", "Other Income"],
    "expense": ["Food & Dining", "Transport", "Housing", "Entertainment", "Healthcare", "Shopping", "Education", "Utilities", "Other Expense"]
}

class Transaction(BaseModel):
    type: str  # "income" or "expense"
    amount: float
    category: str
    description: Optional[str] = ""
    date: Optional[str] = None

class TransactionResponse(BaseModel):
    id: int
    type: str
    amount: float
    category: str
    description: str
    date: str

BASE_DIR = Path(__file__).parent

@app.get("/")
def root():
    return FileResponse(BASE_DIR / "index.html")

@app.get("/categories")
def get_categories():
    return CATEGORIES

@app.get("/transactions", response_model=List[TransactionResponse])
def get_transactions():
    return transactions

@app.post("/transactions", response_model=TransactionResponse)
def add_transaction(t: Transaction):
    global transaction_id_counter
    new_t = {
        "id": transaction_id_counter,
        "type": t.type,
        "amount": t.amount,
        "category": t.category,
        "description": t.description or "",
        "date": t.date or datetime.now().strftime("%Y-%m-%d")
    }
    transactions.append(new_t)
    transaction_id_counter += 1
    return new_t

@app.delete("/transactions/{transaction_id}")
def delete_transaction(transaction_id: int):
    global transactions
    original_len = len(transactions)
    transactions = [t for t in transactions if t["id"] != transaction_id]
    if len(transactions) == original_len:
        raise HTTPException(status_code=404, detail="Transaction not found")
    return {"message": "Deleted successfully"}

@app.get("/summary")
def get_summary():
    total_income = sum(t["amount"] for t in transactions if t["type"] == "income")
    total_expense = sum(t["amount"] for t in transactions if t["type"] == "expense")
    balance = total_income - total_expense

    # By category
    category_totals = {}
    for t in transactions:
        cat = t["category"]
        category_totals[cat] = category_totals.get(cat, 0) + t["amount"]

    # By month
    monthly = {}
    for t in transactions:
        month = t["date"][:7]  # YYYY-MM
        if month not in monthly:
            monthly[month] = {"income": 0, "expense": 0}
        monthly[month][t["type"]] += t["amount"]

    return {
        "total_income": total_income,
        "total_expense": total_expense,
        "balance": balance,
        "category_totals": category_totals,
        "monthly": monthly
    }

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)