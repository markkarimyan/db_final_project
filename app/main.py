from fastapi import FastAPI, Depends, Query
from sqlalchemy.orm import Session
from sqlalchemy import func, text
from typing import List, Optional
from datetime import date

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




# add new project
@app.post("/projects", response_model=schemas.Project)
def create_project(project: schemas.ProjectCreate, db: Session = Depends(get_db)):
    return crud.create_project(db, project)

# list all projects
@app.get("/projects", response_model=List[schemas.Project])
def list_projects(db: Session = Depends(get_db)):
    return crud.get_projects(db)


# add employee
@app.post("/employees", response_model=schemas.Employee)
def create_employee(employee: schemas.EmployeeCreate, db: Session = Depends(get_db)):
    return crud.create_employee(db, employee)

# list employees
@app.get("/employees", response_model=List[schemas.Employee])
def list_employees(db: Session = Depends(get_db)):
    return crud.get_employees(db)


# add assignment
@app.post("/assignments", response_model=schemas.Assignment)
def create_assignment(assign: schemas.AssignmentCreate, db: Session = Depends(get_db)):
    return crud.create_assignment(db, assign)

# list assignments
@app.get("/assignments", response_model=List[schemas.Assignment])
def list_assignments(db: Session = Depends(get_db)):
    return crud.get_assignments(db)



@app.get("/projects/search-json")
def search_projects_in_json(
    query: str = Query(..., description="Regex or substring to search in extra_info"),
    db: Session = Depends(get_db)
):

    return db.query(models.Project).filter(
        text(f"(extra_info::text) ~* :pattern")
    ).params(pattern=query).all()


@app.get("/projects/filter", response_model=List[schemas.Project])
def filter_projects(
    min_trud: Optional[int] = Query(None),
    max_trud: Optional[int] = Query(None),
    min_deadline: Optional[date] = Query(None),
    max_deadline: Optional[date] = Query(None),
    db: Session = Depends(get_db)
):
    q = db.query(models.Project)

    # apply filters only if user gave them
    if min_trud is not None:
        q = q.filter(models.Project.trud >= min_trud)
    if max_trud is not None:
        q = q.filter(models.Project.trud <= max_trud)
    if min_deadline is not None:
        q = q.filter(models.Project.deadline >= min_deadline)
    if max_deadline is not None:
        q = q.filter(models.Project.deadline <= max_deadline)

    return q.all()



@app.get("/projects/with-employees")
def projects_with_employee_count(db: Session = Depends(get_db)):
    # count how many assignments each project has, even if 0
    result = (
        db.query(
            models.Project.project_name,
            models.Project.deadline,
            models.Project.trud,
            func.count(models.Assignment.id).label("employee_count")
        )
        .join(
            models.Assignment,
            models.Project.id == models.Assignment.project_id,
            isouter=True
        )
        .group_by(
            models.Project.id,
            models.Project.project_name,
            models.Project.deadline,
            models.Project.trud
        )
        .all()
    )
    return result


# list projects with pagination
@app.get("/projects/paginated", response_model=List[schemas.Project])
def paginated_projects(
    page: int = Query(1, ge=1),          # page starts at 1
    size: int = Query(20, ge=1, le=100), # items per page
    db: Session = Depends(get_db)
):
    # calculate how many rows to skip
    skip = (page - 1) * size

    q = db.query(models.Project).offset(skip).limit(size)
    return q.all()



@app.put("/assignments/fix-delays")
def fix_assignment_delays(db: Session = Depends(get_db)):
    # find assignments finished before expected date (kinda wrong)
    rows = db.query(models.Assignment).filter(
        models.Assignment.real_date < models.Assignment.expected_date
    ).all()

    # fix them
    for a in rows:
        a.real_date = a.expected_date

    db.commit()
    return {"updated": len(rows)}



@app.get("/employees/workload")
def employee_workload(db: Session = Depends(get_db)):
    return db.query(
        models.Employee.fio,
        models.Employee.employee_role,
        func.count(models.Assignment.id).label("assignments_count")
    ).join(
        models.Assignment,
        models.Employee.id == models.Assignment.employee_id,
        isouter=True
    ).group_by(
        models.Employee.id
    ).all()



@app.get("/projects/sorted", response_model=List[schemas.Project])
def sorted_projects(
    sort_by: str = Query("deadline", regex="^(deadline|trud|project_name)$"),
    order: str = Query("asc", regex="^(asc|desc)$"),
    db: Session = Depends(get_db)
):
    q = db.query(models.Project)

    # convert string field name to actual column
    sort_column = getattr(models.Project, sort_by)

    # order ASC or DESC depending on query param
    q = q.order_by(sort_column.asc() if order == "asc" else sort_column.desc())

    return q.all()
