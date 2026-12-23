import csv
import json
from pathlib import Path

import requests

BASE_DIR = Path(__file__).resolve().parent
STUDENT_CSV = BASE_DIR / "students.csv"
RESULTS_JSON = BASE_DIR / "student_results.json"

def calculate_grade(average):
    if average >= 90:
        return "A"
    if average >= 75:
        return "B"
    if average >= 60:
        return "C"
    return "D"

def read_student_records():
    students = []
    with STUDENT_CSV.open("r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            row = {
                key.strip(): value.strip()
                for key, value in row.items()
                if key is not None and value is not None
            }
            python = int(row["Python"])
            maths = int(row["Maths"])
            science = int(row["Science"])
            total = python + maths + science
            average = total / 3
            students.append({
                "Roll_No": row["Roll_No"],
                "Name": row["Name"],
                "Total": total,
                "Average": round(average, 2),
                "Grade": calculate_grade(average),
            })
    return students

def fetch_supplementary_data():
    url = "https://jsonplaceholder.typicode.com/users"
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        print("\nAPI Data Fetched Successfully!")
        return response.json()
    except requests.RequestException as error:
        print(f"Error fetching API data: {error}")
        return []

def main():
    students = read_student_records()

    print("Student Results:")
    for student in students:
        print(student)

    api_data = fetch_supplementary_data()
    combined_data = {
        "student_records": students,
        "supplementary_api_data": api_data,
    }

    with RESULTS_JSON.open("w", encoding="utf-8") as file:
        json.dump(combined_data, file, indent=4)
    print("\nData successfully saved to JSON file!")

if __name__ == "__main__":
    main()
