from fastapi import FastAPI,HTTPException,Depends
from database import engine, get_db
from typing import List
from schema import CreateEmployee, Employee
import model, schema
from model import Base
from sqlalchemy.orm import Session

app = FastAPI(title="Employee Management System")

Base.metadata.create_all(bind=engine)
@app.post("/employees/",response_model=schema.Employee)
def create_employee(emp:schema.CreateEmployee, db: Session = Depends(get_db)):
    new_emp=model.Employee(name=emp.name,email=emp.email,department=emp.department,salary=emp.salary)
    db.add(new_emp)
    db.commit()
    db.refresh(new_emp)
    return new_emp
@app.get("/employees/",response_model=list[schema.Employee])
def get_employee(db: Session = Depends(get_db)):
    return db.query(model.Employee).all()
@app.get("/employees/{id}",response_model=schema.Employee)
def get_employee(id:int,db:Session=Depends(get_db)):
    db_emp=db.query(model.Employee).filter(model.Employee.id==id).first()
    if not db_emp:
        raise HTTPException(status_code=404, detail="Employee not found")
    return db_emp
@app.put("/employers/{id}",response_model=schema.Employee)
def update_employee(id:int,emp:schema.CreateEmployee,db:Session=Depends(get_db)):
    db_emp=db.query(model.Employee).filter(model.Employee.id==id).first()
    if not db_emp:
        raise HTTPException(status_code=404, detail="Employee not found")
    db_emp.name=emp.name
    db_emp.email=emp.email
    db_emp.department=emp.department
    db_emp.salary=emp.salary
    db.commit()
    db.refresh(db_emp)
    return db_emp
@app.delete("/employees/{id}/",response_model=schema.Employee)
def delete_employee(id:int,db:Session=Depends(get_db)):
    db_emp=db.query(model.Employee).filter(model.Employee.id==id).first()
    if not db_emp:
        raise HTTPException(status_code=404, detail="Employee not found")
    db.delete(db_emp)
    db.commit()
    return db_emp