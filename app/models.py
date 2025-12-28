from sqlalchemy import Column, Integer, String, Date, ForeignKey
from sqlalchemy.orm import relationship
from .database import Base


class Project(Base):
    __tablename__ = "projects"

    id = Column(Integer, primary_key=True, index=True)
    project_name = Column(String, unique=True, index=True)
    deadline = Column(Date)
    trud = Column(Integer)


    assignments = relationship("Assignment", back_populates="project")


class Employee(Base):
    __tablename__ = "employee"

    id = Column(Integer, primary_key=True, index=True)
    employee_role = Column(String(50), nullable=False)
    fio = Column(String(100), nullable=False)

    assignments = relationship("Assignment", back_populates="employee")


class Assignment(Base):
    __tablename__ = "assignments"

    id = Column(Integer, primary_key=True, index=True)
    date_of_release = Column(Date, nullable=False)
    expected_date = Column(Date, nullable=False)
    real_date = Column(Date, nullable=False)
    trud = Column(String(10), nullable=False)

    employee_id = Column(Integer, ForeignKey("employee.id"), nullable=False)
    project_id = Column(Integer, ForeignKey("projects.id"), nullable=False)  # <-- FIX HERE

    employee = relationship("Employee", back_populates="assignments")
    project = relationship("Project", back_populates="assignments")
