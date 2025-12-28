import requests
import random
from datetime import datetime, timedelta

API = "http://127.0.0.1:8000"


# ------- helpers -------
def rand_date():
    start = datetime(2024, 1, 1)
    days = random.randint(0, 900)
    return (start + timedelta(days=days)).strftime("%Y-%m-%d")


def random_string(prefix, length=6):
    return prefix + "_" + ''.join(random.choice("ABCDEFGHIJKLMNOPQRSTUVWXYZ") for _ in range(length))


# ------- create data -------
def create_projects(n=100):
    print("Creating projects...")
    for _ in range(n):
        data = {
            "project_name": random_string("Proj"),
            "deadline": rand_date(),
            "trud": str(random.randint(10, 999))
        }
        requests.post(f"{API}/projects", json=data)

    res = requests.get(f"{API}/projects").json()
    return [p["id"] for p in res]


def create_employees(n=200):
    print("Creating employees...")
    for _ in range(n):
        data = {
            "employee_role": random.choice(["Developer", "Manager", "Designer", "QA", "DevOps"]),
            "fio": random_string("FIO")
        }
        requests.post(f"{API}/employees", json=data)

    res = requests.get(f"{API}/employees").json()
    return [e["id"] for e in res]


def create_assignments(projects, employees, n=10000):
    print("Creating assignments...")
    success = 0
    fail = 0

    for _ in range(n):
        data = {
            "date_of_release": rand_date(),
            "expected_date": rand_date(),
            "real_date": rand_date(),
            "trud": str(random.randint(1, 500)),
            "employee_id": random.choice(employees),
            "project_id": random.choice(projects),
        }

        r = requests.post(f"{API}/assignments", json=data)

        if r.status_code == 200:
            success += 1
        else:
            fail += 1
            print("\nAssignment insert failed:")
            print("Request data:", data)
            try:
                print("Response:", r.json())
            except:
                print("Response:", r.text)

    print(f"\n--- RESULTS ---")
    print(f"✔ Successful assignments: {success}")
    print(f"Failed assignments: {fail}")


if __name__ == "__main__":
    projects = create_projects()
    employees = create_employees()
    create_assignments(projects, employees)
    print("DONE! Database filled")
