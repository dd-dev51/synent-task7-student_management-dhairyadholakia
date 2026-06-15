import csv
import json
import os
from student import Student

# ─── Auto-detect correct folder path ─────────────────────
BASE_DIR  = os.path.dirname(os.path.abspath(__file__))
DATA_DIR  = os.path.join(BASE_DIR, "data")
CSV_FILE  = os.path.join(DATA_DIR, "students.csv")
JSON_FILE = os.path.join(DATA_DIR, "students.json")

CSV_HEADERS = ["student_id", "name", "age", "grade", "email"]


# ─── Auto-create data folder and files if missing ────────
def initialize_storage():
    os.makedirs(DATA_DIR, exist_ok=True)

    if not os.path.exists(CSV_FILE):
        with open(CSV_FILE, "w", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=CSV_HEADERS)
            writer.writeheader()

    if not os.path.exists(JSON_FILE):
        with open(JSON_FILE, "w") as file:
            json.dump([], file)


# ─── CSV Functions ────────────────────────────────────────
def load_from_csv():
    students = []
    if not os.path.exists(CSV_FILE):
        return students
    with open(CSV_FILE, "r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            students.append(Student(
                row["student_id"],
                row["name"],
                row["age"],
                row["grade"],
                row["email"]
            ))
    return students


def save_to_csv(students):
    with open(CSV_FILE, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=CSV_HEADERS)
        writer.writeheader()
        for student in students:
            writer.writerow(student.to_dict())


# ─── JSON Functions ───────────────────────────────────────
def load_from_json():
    students = []
    if not os.path.exists(JSON_FILE):
        return students
    with open(JSON_FILE, "r") as file:
        data = json.load(file)
        for item in data:
            students.append(Student(
                item["student_id"],
                item["name"],
                item["age"],
                item["grade"],
                item["email"]
            ))
    return students


def save_to_json(students):
    with open(JSON_FILE, "w") as file:
        json.dump([s.to_dict() for s in students], file, indent=4)