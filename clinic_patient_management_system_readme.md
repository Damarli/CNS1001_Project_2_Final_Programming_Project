# Clinic Patient Management System

## a. Project Title
**Clinic Patient Management System** (CNS1001 Contemporary Programming — Project 2)

---

## b. Student Information
* **Member 1:** Damarli Anderson — ID: `2501915`
* **Member 2:** Adjatay Johnson — ID: `2409451`
* **Course:** CNS1001 — Contemporary Programming (Semester 1, 2026)
* **Institution:** University of Technology, Jamaica (School of Computing and Information Technology)
* **Group Number:** `[Insert Group #]`

---

## c. Problem Statement
Small and medium-sized clinics often struggle with manual paper-based patient intake, appointment scheduling, and medical record tracking, which can lead to misplaced files, scheduling conflicts, and unauthorized access to sensitive patient information.

We chose this problem because clinic record management is a practical, real-world workflow that naturally demonstrates structured data handling, input validation, and access control. The intended users are clinic receptionists, nurses, and attending doctors who need a fast, organized terminal-based tool to register patients, schedule appointments for both registered and walk-in visitors, update medical histories, and generate clinic status summaries.

---

## d. Program Description
The **Clinic Patient Management System** is a menu-driven Python console application that manages patient profiles, appointment bookings, and clinical visit notes in memory.

### Main Features
1. **Register Patient (`[1]`):** Collects patient demographics (first name, last name, validated date of birth, sex, contact number, and known illnesses/allergies) and assigns a unique sequential ID (`PAT-001`, `PAT-002`, etc.).
2. **Book Appointment (`[2]`):** Books appointments for either existing registered patients (looked up by `PAT-###` ID) or unregistered visitors (assigned a temporary `TMP-###` ID), validating the appointment date, time slot, and reason for visit.
3. **Add Medical Record (`[3]`):** Looks up a registered patient by ID and appends a timestamped consultation entry (doctor's name, current date, and clinical notes) to their medical history.
4. **View Individual Patient (`[4]`):** Retrieves and displays a specific patient's full demographic profile and complete medical record history.
5. **View All Records (`[5]`):** Generates a formatted **Clinic System Status Report** listing all registered patients, their nested medical records, all scheduled appointments, and total record counts.
6. **Password Authorization & Exit (`[6]`):** Protects critical data-modifying operations and individual patient profile lookups using a 3-attempt system password check (`verify_password()`), and allows clean exit from the menu loop.

### Overall Program Flow
When executed, `main()` displays a welcome banner and enters a continuous `while True` menu loop powered by `main_menu()` and Python's `match` / `case` control structure. For each selected option, the program validates every user input via helper functions (`non_empty_text()`, `date_check()`, `find_patient()`), requests password authorization via `verify_password()` before committing changes or viewing private records, and prompts the user via `add_more()` whether to repeat the operation or return to the main menu.

---

## e. Programming Concepts Used
* **Functions:** Modularized the program into seven user-defined functions (`main()`, `main_menu()`, `non_empty_text()`, `date_check()`, `find_patient()`, `verify_password()`, and `add_more()`) to eliminate repetitive validation and menu code.
* **Loops (`while` and `for`):** Used `while True` loops for the main menu, continuous input re-prompting on invalid entries, and multi-record entry loops (`add_more()`). Used `for` loops to search patient lists by ID and iterate through patients, nested medical records, and appointments when generating reports.
* **Conditionals (`match`/`case` and `if`/`elif`/`else`):** Used Python `match`/`case` statements to route main menu selections (`1–6`) and categorical choices (sex selection), alongside `if`/`else` checks for ID formatting, record existence, and authorization outcomes.
* **Lists and Dictionaries:** Stored system data in two primary lists of dictionaries (`patients` and `appointments`), with each patient dictionary containing a nested list of medical record dictionaries (`medical_records`).
* **Input Validation & `try`/`except`:** Enforced non-blank strings (`non_empty_text()`), valid `YYYY-MM-DD` dates with past/future boundary rules (`date_check()`), ID prefix checks (`.startswith("PAT-")`), and `try`/`except ValueError` blocks around integer menu inputs and date parsing so malformed input never crashes the program.

---

## f. How to Run the Program
1. **Verify Python Version:** Ensure **Python 3.10 or higher** is installed (required for `match`/`case` syntax). Check your version in a terminal:
   ```bash
   python --version
   ```
   *(State your exact version here, e.g., `Python 3.12.x`)*
2. **Download / Clone the Repository:**
   ```bash
   git clone <your-github-repository-url>
   cd <repository-folder>
   ```
3. **Run the Script:**
   ```bash
   python CNS1001_Project2_Group#_project.py
   ```
4. **Default Authorization Password:** When prompted to authorize changes or view individual patient records, enter:
   ```text
   admin123
   ```

---

## g. Required Libraries
* **`datetime` (Python Standard Library):** Used in `date_check()` and medical record creation to parse and validate user-entered dates (`strptime`), enforce past/future date constraints against `datetime.date.today()`, and automatically timestamp new medical records in ISO format (`YYYY-MM-DD`).
* *No third-party external libraries are required (`requirements.txt` is not needed).*

---

## h. Sample Inputs and Outputs
```text
==================================================
    Welcome to the Clinic Patient Management System
==================================================

==================================================
       CLINIC PATIENT MANAGEMENT SYSTEM       
==================================================
 [1] Register Patient
 [2] Book Appointment
 [3] Add Medical Record
 [4] View Individual Patient
 [5] View All Records
 [6] Exit System
==================================================
Select an option (1-6): 1

--- REGISTER NEW PATIENT ---
Enter first name: Sarah
Enter last name: Campbell
Enter date of birth (YYYY-MM-DD): 1998-04-22
Select Sex:
 [1] Male (M)
 [2] Female (F)
 [3] Other
Enter choice (1-3): 2
Enter contact number (no spaces or dashes): 8765550199
Enter known illnesses/allergies (or 'None'): Asthma
Enter system password to authorize changes: admin123

[Success] Patient PAT-002 (Sarah Campbell) registered successfully!

Would you like to register another Patient? (y/n): n
```

---

## i. Manual Testing and Validation
*(Note: Replace or supplement the sample actual outputs below with your pasted terminal outputs or screenshots from your final test run.)*

| Test Case | Input | Expected Output | Actual Output | Result |
| :--- | :--- | :--- | :--- | :--- |
| **1. Valid menu & patient registration** | Menu: `1`, Name: `Sarah Campbell`, DOB: `1998-04-22`, Sex: `2`, Contact: `8765550199`, Illnesses: `Asthma`, Password: `admin123` | Patient registered as `PAT-002` and added to `patients` list with confirmation message. | `[Success] Patient PAT-002 (Sarah Campbell) registered successfully!` | Pass |
| **2. Invalid menu choice (non-numeric)** | Menu: `abc` | `ValueError` caught by `try/except`; error message displayed and menu re-prompted without crashing. | `[!] Invalid input! Please enter a valid number.` | Pass |
| **3. Invalid date format & future DOB** | DOB: `22-04-1998`, then DOB: `2030-01-01` | Rejects non-`YYYY-MM-DD` format and rejects future date for date of birth. | `Invalid format! Please use YYYY-MM-DD...` then `Invalid date! Date cannot be in the future.` | Pass |
| **4. Empty / whitespace-only input (Boundary)** | First name: `"   "` (spaces/Enter) | `non_empty_text()` rejects blank string and re-prompts user. | `Invalid input! Field cannot be empty.` | Pass |
| **5. Unauthorized password attempt** | Password: `wrongpass` (3 times) | Rejects each wrong attempt, decrements counter, and discards changes after 3 failures. | `[!] Authorization failed. Changes discarded.` | Pass |
| **6. Non-existent Patient ID lookup** | Menu: `4`, Patient ID: `PAT-999` | Displays message stating Patient ID was not found without crashing. | `Patient ID not found in system records.` | Pass |

---

## j. Challenges and Lessons Learned
* **Challenge 1 — Handling Both Registered and Walk-In Appointments:** Initially, appointments assumed every visitor already had a `PAT-###` ID. We solved this by adding a branch in Option 2 that checks whether the visitor is registered; if not, the system counts existing temporary records and generates a sequential `TMP-###` ID automatically.
* **Challenge 2 — Preventing Unauthorized Modifications & Bad Inputs:** Ensuring that invalid dates or accidental blank entries did not corrupt dictionary fields required centralizing validation into dedicated helper functions (`non_empty_text()` and `date_check()`) and gating list updates behind `verify_password()`. We also learned how to resolve Git merge conflicts cleanly when collaborating across branches on GitHub.

---

## k. AI Assistance Disclosure and References
* **AI Tool Used:** Google Gemini (Web).
* **Types of Questions Asked:** Clarifying Python `match`/`case` syntax, debugging PyCharm static type-checker warnings on mixed lists/dictionaries, understanding Git merge conflict resolution, and structuring documentation to align with the project rubric.
* **How Answers Were Checked:** Every code suggestion was reviewed line-by-line by both group members, adapted to match our own variable naming conventions and design structure, and manually tested in PyCharm across valid, invalid, and boundary inputs to confirm full understanding and error-free execution.
* **Outside References:** Python 3 Official Documentation (`datetime` module and `match` statements).

---

## l. Declaration of Authorship
> "We declare that this work is our own, that any AI assistance is fully disclosed in this README, and that each of us can explain every part of the submitted code."

* **Signed:** Damarli Anderson (`2501915`)
* **Signed:** Adjatay Johnson (`2409451`)

---

## m. Member Contribution Report
* **Damarli Anderson (`2501915`):**
  * Designed the core data structures (`patients` and `appointments` lists of dictionaries) and `main_menu()` / `match`-`case` control flow.
  * Implemented patient registration (`case 1`), appointment booking (`case 2`), and input validation helpers (`non_empty_text()`, `date_check()`).
  * Conducted manual testing on registration, date boundary checks, and menu error handling, and co-authored `README.md`.
* **Adjatay Johnson (`2409451`):**
  * Implemented medical record additions (`case 3`), individual patient lookup (`case 4`), and the formatted Clinic System Status Report (`case 5`).
  * Built `find_patient()`, `verify_password()`, and `add_more()` helper functions to enforce authorization and repeatable workflows.
  * Conducted manual testing on password verification, record lookups, and report formatting, and co-authored `README.md`.