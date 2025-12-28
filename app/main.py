from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from typing import List

from .database import SessionLocal, engine
from . import models, schemas, crud

models.Base.metadata.create_all(bind=engine)

app = FastAPI()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# ---- PROJECT ----
@app.post("/projects", response_model=schemas.Project)
def create_project(project: schemas.ProjectCreate, db: Session = Depends(get_db)):
    return crud.create_project(db, project)


@app.get("/projects", response_model=List[schemas.Project])
def list_projects(db: Session = Depends(get_db)):
    return crud.get_projects(db)


# ---- EMPLOYEE ----
@app.post("/employees", response_model=schemas.Employee)
def create_employee(emp: schemas.EmployeeCreate, db: Session = Depends(get_db)):
    return crud.create_employee(db, emp)


@app.get("/employees", response_model=List[schemas.Employee])
def list_employees(db: Session = Depends(get_db)):
    return crud.get_employees(db)


# ---- ASSIGNMENT ----
@app.post("/assignments", response_model=schemas.Assignment)
def create_assignment(assign: schemas.AssignmentCreate, db: Session = Depends(get_db)):
    return crud.create_assignment(db, assign)


@app.get("/assignments", response_model=List[schemas.Assignment])
def list_assignments(db: Session = Depends(get_db)):
    return crud.get_assignments(db)
