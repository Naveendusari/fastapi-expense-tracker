from fastapi import FastAPI,HTTPException
from sqlmodel import Field,Session,SQLModel,create_engine,select
class Expenses(SQLModel, table=True):
    id :int | None =Field(default=None,primary_key=True)
    title:str
    amount:float
    category:str

sqlite_url ="sqlite:///expenses.db"
engine = create_engine(sqlite_url)

def create_db_and_tables():
    SQLModel.metadata.create_all(engine)

app =FastAPI()
@app.on_event("startup")
def on_startup():
    create_db_and_tables()

@app.get("/")
def home():
    return{"message":"kitchen is oprn with a real database"}

@app.post("/expenses")
def add_expenses(expense: Expenses):
    with Session(engine) as session:
        session.add(expense)
        session.commit()
        session.refresh(expense)
        return expense

@app.get("/expenses")
def get_expense(category :str | None =None):
    with Session(engine) as session:
        statement =select(Expenses)
        if category:
            statemate = statement.where(Expenses.category == category)
        expenses = session.exec(select(Expenses)).all()
        return {"expenses":expenses}

@app.delete("/expenses/{expense_id}")
def delete_expense(expense_id:int):
    with Session(engine) as session:
        expense = session.get(Expenses, expense_id)
        if not expense:
            raise HTTPException(status_code=404,detail="expense not found ")
        session.delete(expense)
        session.commit()
        return{"status":"deleted","id": expense_id}
@app.get("/expenses/summary")
def get_summary():
    with Session(engine) as session:
        expenses = session.exec(select(Expenses)).all()
        total = sum(item.amount for item in expenses)
        return {"total_spent": total,"count": len(expenses)}

@app.put("/expenses/{expense_id}")
def update_expense(expense_id: int ,updated_data:Expenses):
    with Session (engine) as session :
        expense = session.get(Expenses,expense_id)
        if not expense:
            raise HTTPException (status_code=404, detail ="expense not found")
        expense.title = updated_data.title
        expense.amount =updated_data.amount
        expense.category =updated_data.category
        session.add(expense)
        session.commit()
        session.refresh(expense)
        return expense
