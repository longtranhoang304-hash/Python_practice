"""
main.py
Purpose: Terminal menu + input validation + connect to ClinicManager + launch dashboard.
Group members: Hoang Long Tran - 8202730, Iftekar Ahmed - 8206348
Date: 23 February 2026
"""

from classes import Doctor, Nurse, Patient, VIPPatient
from dashboard import launch_dashboard
from manager import ClinicManager


def get_non_empty(prompt: str) -> str:
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Error: input cannot be empty.")


def get_float(prompt: str) -> float:
    while True:
        raw = input(prompt).strip()
        try:
            value = float(raw)
            return value
        except ValueError:
            print("Error: please enter a valid number.")


def get_int(prompt: str) -> int:
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)
            return value
        except ValueError:
            print("Error: please enter a whole number.")


def name_is_duplicate(existing_names: list[str], new_name: str) -> bool:
    return new_name.lower() in [n.lower() for n in existing_names]


def run_menu() -> None:
    clinic_name = get_non_empty("Enter clinic name: ")
    clinic = ClinicManager(clinic_name)

    while True:
        print("\n--- Clinic Management System ---")
        print("1) Add Nurse")
        print("2) Add Doctor")
        print("3) Add Patient")
        print("4) Add VIP Patient")
        print("5) View Staff List")
        print("6) View Patient List")
        print("7) Search Person by Name")
        print("8) Record Patient Attended by Nurse")
        print("9) Launch Daily Report Dashboard")
        print("10) Daily Report (terminal)")
        print("0) Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            name = get_non_empty("Nurse name: ")
            if name_is_duplicate([s.name for s in clinic.staff], name):
                print("Error: duplicate staff name.")
                continue
            staff_id = get_non_empty("Staff ID: ")
            hours = get_float("Hours worked today: ")
            clinic.add_staff(Nurse(name, staff_id, hours))
            print("Nurse added.")

        elif choice == "2":
            name = get_non_empty("Doctor name: ")
            if name_is_duplicate([s.name for s in clinic.staff], name):
                print("Error: duplicate staff name.")
                continue
            staff_id = get_non_empty("Staff ID: ")
            hours = get_float("Hours worked today: ")
            budget = get_float("Shift budget: ")
            clinic.add_staff(Doctor(name, staff_id, hours, budget))
            print("Doctor added.")

        elif choice == "3":
            name = get_non_empty("Patient name: ")
            if name_is_duplicate([p.name for p in clinic.patients], name):
                print("Error: duplicate patient name.")
                continue
            contact = get_non_empty("Contact detail: ")
            patient = Patient(name, contact)
            patient.record_visit()  # first visit when added
            clinic.add_patient(patient)
            print("Patient added.")

        elif choice == "4":
            name = get_non_empty("VIP patient name: ")
            if name_is_duplicate([p.name for p in clinic.patients], name):
                print("Error: duplicate patient name.")
                continue
            contact = get_non_empty("Contact detail: ")
            tier = get_int("VIP tier (e.g., 1-3): ")
            vip = VIPPatient(name, contact, tier)
            vip.record_visit()
            clinic.add_patient(vip)
            print("VIP patient added.")

        elif choice == "5":
            staff_list = clinic.list_staff()
            if not staff_list:
                print("No staff found.")
            else:
                print("\n--- Staff ---")
                for s in staff_list:
                    print(s)

        elif choice == "6":
            patient_list = clinic.list_patients()
            if not patient_list:
                print("No patients found.")
            else:
                print("\n--- Patients ---")
                for p in patient_list:
                    print(p)

        elif choice == "7":
            name = get_non_empty("Enter name to search: ")
            staff = clinic.find_staff_by_name(name)
            patient = clinic.find_patient_by_name(name)
            if staff:
                print("Found staff:", staff)
            if patient:
                print("Found patient:", patient)
            if not staff and not patient:
                print("No match found.")

        elif choice == "8":
            nurse_name = get_non_empty("Nurse name (to record attendance): ")
            ok = clinic.record_patient_attended(nurse_name)
            if ok:
                print("Attendance recorded.")
            else:
                print("Error: nurse not found.")

        elif choice == "9":
            launch_dashboard(clinic)

        elif choice == "10":
            report = clinic.daily_report()
            print("\n--- Daily Report ---")
            for k, v in report.items():
                print(f"{k}: {v}")
        elif choice == "0":
            break

if __name__ == "__main__":
    run_menu()
