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
        if value == '':
            value = input("Field cannot be empty: ")
        else:
            return value


non_empty_text(input("Enter patient id: "))
