\c normalization;

CREATE TABLE employees (
    id SERIAL PRIMARY KEY,
    fio TEXT NOT NULL,
    role TEXT,
    salary INTEGER
);

CREATE TABLE tasks (
    id SERIAL PRIMARY KEY,
    employee_id INTEGER REFERENCES employees(id) ON DELETE CASCADE,
    task_name TEXT NOT NULL,
    status TEXT DEFAULT 'pending'
);
