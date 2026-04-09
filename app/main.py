from fastapi import FastAPI
from app.salary import calculate_net_salary

app = FastAPI()

employees = {
    1: {"name": "sunil", "salary": 10000, "country": "India"}
}

@app.get("/")
def home():
    return {"message": "API running"}

@app.get("/employees/{emp_id}")
def get_employee(emp_id: int):
    return employees.get(emp_id)

@app.get("/employees/{emp_id}/salary")
def get_salary(emp_id: int):
    emp = employees.get(emp_id)
    net = calculate_net_salary(emp["salary"], emp["country"])
    return {"name": emp["name"], "net_salary": net}