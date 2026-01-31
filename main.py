import models, schema, crud
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from database import engine, sessionLocal, Base
from typing import List

Base.metadata.create_all(bind=engine)

app=FastAPI()

#dependency with the DB
def get_db():
    db=sessionLocal()
    try:
        yield db
    finally:
        db.close()

#endpoints
#create an employee
@app.post('/employees',response_model=schema.EmployeeOut)
def create_employee(employee: schema.EmployeeCreate, db: Session= Depends(get_db)):
    return crud.create_employee(db, employee)

#get all employees
@app.get('/employees', response_model=List[schema.EmployeeOut])
def get_employees(db: Session=Depends(get_db)):
    return crud.get_employees(db)

@app.get('/employees/{emp_id}', response_model=schema.EmployeeOut)
def get_employee(emp_id: int, db:Session= Depends(get_db)):
    employee= crud.get_employee(db, emp_id)
    if employee is None:
        raise HTTPException(status_code=404, detail='employee not found')
    return employee

#4 update employee
@app.put('/employees/{emp_id}', response_model=schema.EmployeeOut)
def update_employee(emp_id: int, employee: schema.EmployeeUpdate, db: Session=Depends(get_db)):
    db_employee= crud.update_employee(db, emp_id, employee)
    if db_employee is None:
        raise HTTPException(status_code=404, detail='employee not found')
    return db_employee

@app.delete('/employees/{emp_id}', response_model=dict)
def delete_employee(emp_id: int, db: Session=Depends(get_db)):
    employee= crud.delete_employee(db, emp_id)
    if employee is None:
        raise HTTPException(status_code=404, detail='employee not found')
    return {'detail':'employee deleted'}



