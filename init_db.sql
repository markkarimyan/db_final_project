DROP DATABASE IF EXISTS finaldb;

CREATE DATABASE finaldb
    WITH OWNER user5409
    ENCODING 'UTF8'
    TEMPLATE template0;

\c finaldb;

CREATE TABLE Project (
    project_name VARCHAR(100) PRIMARY KEY,
    deadline DATE NOT NULL,
    trud VARCHAR(10) NOT NULL
);

CREATE TABLE Employee (
    id SERIAL PRIMARY KEY,
    employee_role VARCHAR(50) NOT NULL,
    fio VARCHAR(100) NOT NULL
);

CREATE TABLE Assignments (
    id SERIAL PRIMARY KEY,
    date_of_release DATE NOT NULL,
    expected_date DATE NOT NULL,
    real_date DATE NOT NULL,
    trud VARCHAR(10) NOT NULL,
    employee_id INT NOT NULL REFERENCES Employee(id),
    project_name VARCHAR(100) NOT NULL REFERENCES Project(project_name)
);
