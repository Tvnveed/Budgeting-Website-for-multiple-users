Budget Tracker API

A simple **Budget Tracker API** built with **FastAPI** to track income, expenses, and generate summaries. Designed for easy integration with a frontend (like React, Vue, or plain HTML/JS) and useful for personal finance management.

---

Features

* Track **income** and **expenses** with categories and descriptions
* View all transactions
* Delete transactions
* Generate **summary**:

  * Total income & expenses
  * Balance
  * Totals by category
  * Monthly breakdown
* CORS enabled for frontend integration
* Simple static file serving for a frontend `index.html`

---

Categories

### Income

* Salary
* Freelance
* Investment
* Gift
* Other Income

### Expense

* Food & Dining
* Transport
* Housing
* Entertainment
* Healthcare
* Shopping
* Education
* Utilities
* Other Expense

---

 API Endpoints

| Method | Endpoint                         | Description                                                      |
| ------ | -------------------------------- | ---------------------------------------------------------------- |
| GET    | `/`                              | Serve the frontend index.html                                    |
| GET    | `/categories`                    | Get list of income and expense categories                        |
| GET    | `/transactions`                  | List all transactions                                            |
| POST   | `/transactions`                  | Add a new transaction                                            |
| DELETE | `/transactions/{transaction_id}` | Delete a transaction by ID                                       |
| GET    | `/summary`                       | Get summary stats: totals, category breakdown, monthly breakdown |

---

 Request & Response Examples

### Add a Transaction

**POST `/transactions`**

```json
{
  "type": "expense",
  "amount": 50,
  "category": "Food & Dining",
  "description": "Lunch with friends",
  "date": "2026-02-23"
}
```

**Response:**

```json
{
  "id": 1,
  "type": "expense",
  "amount": 50,
  "category": "Food & Dining",
  "description": "Lunch with friends",
  "date": "2026-02-23"
}
```

### Get Summary

**GET `/summary`**

**Response:**

```json
{
  "total_income": 5000,
  "total_expense": 1200,
  "balance": 3800,
  "category_totals": {
    "Salary": 5000,
    "Food & Dining": 200,
    "Transport": 300,
    "Healthcare": 700
  },
  "monthly": {
    "2026-02": {
      "income": 5000,
      "expense": 1200
    }
  }
}
```

---

Installation

1. Clone the repository:

```bash
git clone <your-repo-url>
cd budget-tracker
```

2. Create a virtual environment:

```bash
python -m venv venv
source venv/bin/activate  # Linux / Mac
venv\Scripts\activate     # Windows
```

3. Install dependencies:

```bash
pip install fastapi uvicorn pydantic
```

4. Run the API:

```bash
uvicorn main:app --reload
```

The API will be available at: `http://127.0.0.1:8000`

---

Usage

* Open `http://127.0.0.1:8000` to view the frontend (if `index.html` exists)
* Use `/transactions` to manage your budget
* Use `/summary` to visualize totals and balances

---

Notes

* Currently uses **in-memory storage**. For production, replace with a database (SQLite, PostgreSQL, etc.)
* CORS is enabled for all origins, adjust in `app.add_middleware` for security

---

Tech Stack

* **Backend:** Python, FastAPI
* **Frontend:** Static HTML (optional, can be replaced with React/Vue)
* **Server:** Uvicorn

---

Future Enhancements

* Persistent storage with database
* User authentication & multi-user support
* Advanced analytics and charts
* Export reports (CSV, PDF)

---


Do you want me to do that?
