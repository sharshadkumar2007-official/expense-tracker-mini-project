import os
from datetime import date
from pymongo import MongoClient
from langchain_core.tools import tool

client = MongoClient(os.getenv("MONGO_URI", "mongodb://localhost:27017"))
expenses = client["expense_tracker"]["expenses"]

@tool
def add_expense(amount: float, category: str, note: str = "", day: str = "") -> str:
    """Save an expense. category: food, travel, shopping, bills or other. day: YYYY-MM-DD, empty means today."""
    day = day or date.today().isoformat()
    expenses.insert_one({"day": day, "amount": amount,
                         "category": category.lower(), "note": note})
    return f"Saved ₹{amount} under {category} on {day}."

@tool
def get_expenses(start_day: str, end_day: str, category: str = "") -> str:
    """Get expenses and their total between two dates (YYYY-MM-DD), optionally for one category."""
    query = {"day": {"$gte": start_day, "$lte": end_day}}
    if category:
        query["category"] = category.lower()
    rows = list(expenses.find(query, {"_id": 0}))
    total = sum(r["amount"] for r in rows)
    return f"Total: ₹{total}\nEntries: {rows}"

TOOLS = [add_expense, get_expenses]