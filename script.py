# Damarli Anderson 2501915
# Adjatay Johnson

import datetime


def non_empty_text(prompt):
    while True:
        value = input(prompt).strip()
        if value:
        if value.strip() == "":
            value = input("Field cannot be empty: ")
        else:
            return value
        print("Input cannot be blank.")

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

def integer_check(prompt, min_val, max_val):
    while True:
        try:
            value = int(input(prompt).strip())
            if min_val <= value <= max_val:
                return value
            print(f"Enter a number between {min_val} and {max_val}.")
        except ValueError:
            print("Invalid input. Enter a whole number.")


def date_check(prompt, allow_future=False):
    today = datetime.date.today()
    while True:
        raw = input(prompt).strip()
        try:
            parsed = datetime.datetime.strptime(raw, "%Y-%m-%d").date()
        except ValueError:
            print("Invalid date. Use YYYY-MM-DD.")
            continue

        if not allow_future and parsed > today:
            print("Date cannot be in the future.")
        if not allow_future and parsed > today:
            print("Date cannot be in the future. Please try again.")
            continue

        return parsed