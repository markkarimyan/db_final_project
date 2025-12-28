import sqlalchemy as sa
from datetime import date
from sqlalchemy.orm import Session
from sqlalchemy import and_
from typing import List, Optional
from . import models, schemas


# ----- PROJECT -----
def create_project(db: Session, project: schemas.ProjectCreate):
    db_project = models.Project(
        project_name=project.project_name,
        deadline=project.deadline,
        trud=project.trud
    )
    db.add(db_project)
    db.commit()
    db.refresh(db_project)
    return db_project


def get_projects(db: Session):
    return db.query(models.Project).all()


def filter_projects(db: Session, min_trud: int, before_date: Optional[date]):
    query = db.query(models.Project).filter(models.Project.trud.cast(sa.Integer) > min_trud)

    if before_date:
        query = query.filter(models.Project.deadline < before_date)

    return query.all()


# ----- EMPLOYEE -----
def create_employee(db: Session, employee: schemas.EmployeeCreate):
    db_employee = models.Employee(
        employee_role=employee.employee_role,
        fio=employee.fio
    )
    db.add(db_employee)
    db.commit()
    db.refresh(db_employee)
    return db_employee


def get_employees(db: Session):
    return db.query(models.Employee).all()


# ----- ASSIGNMENT -----
def create_assignment(db: Session, assignment: schemas.AssignmentCreate):
    db_assignment = models.Assignment(
        date_of_release=assignment.date_of_release,
        expected_date=assignment.expected_date,
        real_date=assignment.real_date,
        trud=assignment.trud,
        employee_id=assignment.employee_id,
        project_id=assignment.project_id   
    )
    db.add(db_assignment)
    db.commit()
    db.refresh(db_assignment)
    return db_assignment



def get_assignments(db: Session):
    return db.query(models.Assignment).all()
