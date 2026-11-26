# Damarli Anderson 2501915
# Adjatay Johnson

import datetime
import csv

patients = [
    {
        "patient_id": "PAT-001",
        "first_name": "John",
        "last_name": "Doe",
        "dob": "",
        "sex": "",
        "contact_number": "",
        "illnesses": "",
        "medical_records": [
            {
                "doctor" : "",
                "date": "",
                "records": ""
            }
        ],
    }
]

appointments = [
    {
        "patient_id": "TMP-001",
        "name": "Jane Doe",
        "date": "",
        "time": "",
        "reason": "",
        "status": ""
    }
]

#function definitions
def non_empty_text(value):
    while True:
        if value.strip() == "":
            value = input("Field cannot be empty: ")
        else:
            return value

def integer_check(prompt):
    while True:
        try:
            value = int(input(prompt).strip())
            if value > 0:
                return value
            print("Field must be greater than 0")
        except ValueError:
            print("Field must be an integer")

def date_check(prompt, allow_future=False):
    today = datetime.date.today()
    while True:
        raw = input(prompt).strip()
        try:
            parsed = datetime.datetime.strptime(raw, "%Y-%m-%d").date()
        except ValueError:
            print("Invalid date. Use YYYY-MM-DD format (e.g., 2002-04-18).")
            continue

        if not allow_future and parsed > today:
            print("Date cannot be in the future. Please try again.")
            continue

        return parsed