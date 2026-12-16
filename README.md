# FastAPI Expense Tracker API

A RESTful backend API built with **FastAPI**, **SQLModel**, and **SQLite** for tracking daily expenses with full CRUD operations and automatic Swagger UI documentation.

## Features
- **Create Expense (`POST /expenses`)**: Validates input using Pydantic/SQLModel schemas and persists records to SQLite.
- **Read Expenses (`GET /expenses`)**: Retrieves all stored expense entries from the database.
- **Delete Expense (`DELETE /expenses/{expense_id}`)**: Removes an expense by ID with `404` error handling if not found.
- **Update Expense (`PUT /expenses/{expense_id}`)**: Modifies an existing expense's title, amount, or category by ID.
- **Filter & Summary (`GET /expenses?category=...` & `GET /expenses/summary`)**: Filters expenses by category and calculates total spending and item count.

## Run Locally
```bash
pip install -r requirements.txt
fastapi dev main.py