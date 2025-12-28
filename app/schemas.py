from pydantic import BaseModel
from datetime import date


# ---- PROJECT ----
class ProjectBase(BaseModel):
    project_name: str
    deadline: date
    trud: str

class ProjectCreate(ProjectBase):
    pass

class Project(ProjectBase):
    id: int
    class Config:
        orm_mode = True


# ---- EMPLOYEE ----
class EmployeeBase(BaseModel):
    employee_role: str
    fio: str

class EmployeeCreate(EmployeeBase):
    pass

class Employee(EmployeeBase):
    id: int
    class Config:
        orm_mode = True


# ---- ASSIGNMENT ----
class AssignmentBase(BaseModel):
    date_of_release: date
    expected_date: date
    real_date: date
    trud: str
    employee_id: int
    project_id: int  

class AssignmentCreate(AssignmentBase):
    pass

class Assignment(AssignmentBase):
    id: int
    class Config:
        orm_mode = True
