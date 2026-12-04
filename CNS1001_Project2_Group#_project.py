# Damarli Anderson 2501915
# Adjatay Johnson 2409451

import datetime

patients = [
    {
        "patient_id": "PAT-001",
        "first_name": "John",
        "last_name": "Doe",
        "dob": "1995-06-15",
        "sex": "M",
        "contact_num": "8765550101",
        "illnesses": "None",
        "medical_records": [
            {
                "doctor": "Dr. Brown",
                "date": "2026-11-10",
                "records": "Routine checkup; vitals normal."
            }
        ],
    }
]

appointments = [
    {
        "patient_id": "TMP-001",
        "name": "Jane Doe",
        "date": "2026-12-05",
        "time": "10:00 AM",
        "reason": "General consultation",
        "status": "Scheduled"
    }
]

sys_password = "admin123"


def main_menu():
    print("\n" + "=" * 50)
    print("       CLINIC PATIENT MANAGEMENT SYSTEM       ")
    print("=" * 50)
    print(" [1] Register Patient")
    print(" [2] Book Appointment")
    print(" [3] Add Medical Record")
    print(" [4] View Individual Patient")
    print(" [5] View All Records")
    print(" [6] Exit System")
    print("=" * 50)


def non_empty_text(prompt):
    while True:
        value = input(prompt).strip()
        if value != "":
            return value
        print("Invalid input! Field cannot be empty.")


def date_check(prompt, allow_future=False):
    today = datetime.date.today()
    while True:
        raw = input(prompt).strip()
        try:
            parsed = datetime.datetime.strptime(raw, "%Y-%m-%d").date()
            if not allow_future and parsed > today:
                print("Invalid date! Date cannot be in the future.")
                continue
            return parsed.isoformat()
        except ValueError:
            print("Invalid format! Please use YYYY-MM-DD (e.g., 2002-05-14).")


def find_patient(search_value):
    for p in patients:
        if search_value.upper() == p["patient_id"]:
            return p
    return None


def verify_password(exit_on_fail=False):
    attempt = 3
    while attempt > 0:
        temp_password = input("Enter system password to authorize: ").strip()
        if temp_password == sys_password:
            return True
        attempt -= 1
        if attempt > 0:
            print(f"Incorrect password. {attempt} attempt(s) left.")
    if exit_on_fail:
        print("\n[!] Authorization failed after 3 attempts. Exiting system.")
    else:
        print("\n[!] Authorization failed after 3 attempts. Returning to main menu.\n")
    return False


def add_more(name, action="add"):
    while True:
        opt = input(f"Would you like to {action} another {name}? (y/n): ").lower().strip()
        if opt == "y":
            return True
        elif opt == "n":
            return False
        else:
            print("Invalid input! Please enter 'y' or 'n'.")


def main():
    print("==================================================")
    print("    Welcome to the Clinic Patient Management System")
    print("==================================================")

    if not verify_password(exit_on_fail=True):
        return

    print("\nAccess granted.\n")

    while True:
        main_menu()
        try:
            choice = int(input("Select an option (1-6): "))
            print()
            match choice:
                case 1:
                    while True:
                        print("--- REGISTER NEW PATIENT ---")
                        temp_first_name = non_empty_text("Enter first name: ")
                        temp_last_name = non_empty_text("Enter last name: ")
                        temp_dob = date_check("Enter date of birth (YYYY-MM-DD): ", allow_future=False)

                        while True:
                            try:
                                sex_choice = int(input("Select Sex:\n [1] Male (M)\n [2] Female (F)\n [3] Other\nEnter choice (1-3): "))
                                match sex_choice:
                                    case 1:
                                        temp_sex = "M"
                                        break
                                    case 2:
                                        temp_sex = "F"
                                        break
                                    case 3:
                                        temp_sex = "Other"
                                        break
                                    case _:
                                        print("Invalid option. Choose between 1 and 3.")
                            except ValueError:
                                print("Invalid input! Please enter a valid number.")

                        temp_contact_num = non_empty_text("Enter contact number (no spaces or dashes): ")
                        temp_illnesses = non_empty_text("Enter known illnesses/allergies (or 'None'): ")

                        new_patient = {
                            "patient_id": "PAT-" + str(len(patients) + 1).zfill(3),
                            "first_name": temp_first_name,
                            "last_name": temp_last_name,
                            "dob": temp_dob,
                            "sex": temp_sex,
                            "contact_num": temp_contact_num,
                            "illnesses": temp_illnesses,
                            "medical_records": []
                        }

                        if not verify_password():
                            break

                        patients.append(new_patient)
                        print(f"\n[Success] Patient {new_patient['patient_id']} ({temp_first_name} {temp_last_name}) registered successfully!\n")

                        if not add_more("Patient", "register"):
                            break
                        print()

                case 2:
                    while True:
                        print("--- BOOK APPOINTMENT ---")
                        while True:
                            try:
                                reg_choice = int(input("Is the visitor already registered?\n [1] Yes (Existing PAT ID)\n [2] No (Assign Temporary TMP ID)\nEnter choice (1-2): "))
                                if reg_choice in (1, 2):
                                    break
                                print("Please enter either 1 or 2.")
                            except ValueError:
                                print("Invalid input! Please enter 1 or 2.")

                        if reg_choice == 1:
                            if not patients:
                                print("[!] No registered patients in the system yet.\n")
                                break

                            search_value = input("Enter Patient ID (e.g., PAT-001): ").strip()
                            while not search_value.upper().startswith("PAT-"):
                                search_value = input("Invalid format. Enter a valid Patient ID (e.g., PAT-001): ").strip()

                            patient = find_patient(search_value)
                            if patient is None:
                                print("Patient ID not found in system records.\n")
                                if not add_more("Appointment", "book"):
                                    break
                                continue

                            temp_id = patient["patient_id"]
                            temp_name = f"{patient['first_name']} {patient['last_name']}"
                            print(f"-> Patient Found: {temp_name}\n")
                        else:
                            count = 0
                            for a in appointments:
                                if a["patient_id"].startswith("TMP-"):
                                    count += 1
                            temp_id = "TMP-" + str(count + 1).zfill(3)
                            temp_name = non_empty_text("Enter visitor full name: ")

                        temp_date = date_check("Enter appointment date (YYYY-MM-DD): ", allow_future=True)
                        temp_time = non_empty_text("Enter appointment time (e.g., 10:30 AM): ")
                        temp_reason = non_empty_text("Enter reason for visit: ")

                        new_appointment = {
                            "patient_id": temp_id,
                            "name": temp_name,
                            "date": temp_date,
                            "time": temp_time,
                            "reason": temp_reason,
                            "status": "Scheduled"
                        }

                        if not verify_password():
                            break

                        appointments.append(new_appointment)
                        print(f"\n[Success] Appointment booked under {temp_id} for {temp_name} on {temp_date} at {temp_time}!\n")

                        if not add_more("Appointment", "book"):
                            break
                        print()

                case 3:
                    while True:
                        print("--- ADD MEDICAL RECORD ---")
                        if not patients:
                            print("[!] No registered patients in the system. Please register a patient first.\n")
                            break

                        search_value = input("Enter registered Patient ID (e.g., PAT-001): ").strip()
                        while not search_value.upper().startswith("PAT-"):
                            search_value = input("Invalid format. Enter a valid Patient ID (e.g., PAT-001): ").strip()

                        patient = find_patient(search_value)
                        if patient is None:
                            print("Patient ID not found in system records.\n")
                        else:
                            print(f"-> Patient Found: {patient['first_name']} {patient['last_name']}\n")
                            temp_doctor = non_empty_text("Enter attending doctor's name: ")
                            temp_notes = non_empty_text("Enter doctor's comments / diagnosis: ")
                            temp_date = datetime.date.today().isoformat()

                            new_record = {
                                "doctor": temp_doctor,
                                "date": temp_date,
                                "records": temp_notes
                            }

                            if not verify_password():
                                break

                            patient["medical_records"].append(new_record)
                            print(f"\n[Success] Medical record added for {patient['patient_id']} on {temp_date}!\n")

                        if not add_more("Medical Record", "add"):
                            break
                        print()

                case 4:
                    while True:
                        print("--- VIEW INDIVIDUAL PATIENT ---")
                        if not patients:
                            print("[!] No registered patients in the system.\n")
                            break

                        search_value = input("Enter Patient ID to view (e.g., PAT-001): ").strip()
                        while not search_value.upper().startswith("PAT-"):
                            search_value = input("Invalid format. Enter a valid Patient ID (e.g., PAT-001): ").strip()

                        patient = find_patient(search_value)
                        if patient is None:
                            print("Patient ID not found in system records.\n")
                        else:
                            if not verify_password():
                                break

                            print("\n" + "-" * 50)
                            print(f"  ID: {patient['patient_id']} | Name: {patient['first_name']} {patient['last_name']}")
                            print(f"  DOB: {patient['dob']} | Sex: {patient['sex']} | Contact: {patient['contact_num']}")
                            print(f"  Known Illnesses: {patient['illnesses']}")
                            print("  Medical Records:")
                            if not patient["medical_records"]:
                                print("    - None")
                            else:
                                for r in patient["medical_records"]:
                                    print(f"    - Date: {r['date']} | Doctor: {r['doctor']} | Notes: {r['records']}")
                            print("-" * 50 + "\n")

                        if not add_more("Patient", "view"):
                            break
                        print()

                case 5:
                    print("\n" + "=" * 60)
                    print("               CLINIC SYSTEM STATUS REPORT               ")
                    print("=" * 60)

                    print("\n[ 1. REGISTERED PATIENTS REPORT ]")
                    print("-" * 60)
                    if not patients:
                        print("  No patients registered in the system.")
                    else:
                        for p in patients:
                            print(f"  ID: {p['patient_id']} | Name: {p['first_name']} {p['last_name']} | DOB: {p['dob']} | Sex: {p['sex']} | Contact: {p['contact_num']}")
                            print(f"    Known Illnesses: {p['illnesses']}")
                            if not p["medical_records"]:
                                print("    Medical Records: None")
                            else:
                                print("    Medical Records:")
                                for r in p["medical_records"]:
                                    print(f"      - {r['date']} | {r['doctor']}: {r['records']}")
                            print("-" * 40)
                        print(f"  -> Total Registered Patients: {len(patients)}")

                    print("\n[ 2. APPOINTMENTS REPORT ]")
                    print("-" * 60)
                    if not appointments:
                        print("  No appointments logged in the system.")
                    else:
                        for a in appointments:
                            print(f"  ID: {a['patient_id']} | Name: {a['name']} | Date: {a['date']} at {a['time']}")
                            print(f"    Reason: {a['reason']} | Status: {a['status']}")
                            print("-" * 40)
                        print(f"  -> Total Appointments: {len(appointments)}")

                    print("\n" + "=" * 60 + "\n")

                case 6:
                    print("\nThank you for using the Clinic Patient Management System. Goodbye!")
                    break

                case _:
                    print("\n[!] Invalid option! Please enter a choice between 1 and 6.\n")
        except ValueError:
            print("\n[!] Invalid input! Please enter a valid number.\n")


main()
