"""
manager.py
Purpose: ClinicManager container class + daily report + data persistence (pickle).
Group members: Hoang Long Tran - 8202730 , Iftekar Ahmed - 8206348
Date: 23 February 2026
"""

from __future__ import annotations

import os
import pickle
from typing import Optional

from classes import Doctor, MedicalStaff, Nurse, Patient, VIPPatient


class ClinicManager:
    """Container class that manages staff and patients and provides operations over them."""

    DATA_FILE = "clinic_data.pkl"

    def __init__(self, clinic_name: str) -> None:
        self.clinic_name = clinic_name
        self.staff: list[MedicalStaff] = []
        self.patients: list[Patient] = []
        self.load_data()

    # ---------- Persistence ----------
    def save_data(self) -> None:
        """Save staff and patient data to disk (pickle)."""
        payload = {
            "clinic_name": self.clinic_name,
            "staff": self.staff,
            "patients": self.patients,
        }
        with open(self.DATA_FILE, "wb") as f:
            pickle.dump(payload, f)

    def load_data(self) -> None:
        """Load staff and patient data if file exists; otherwise start empty."""
        if not os.path.exists(self.DATA_FILE):
            self.staff = []
            self.patients = []
            return

        try:
            with open(self.DATA_FILE, "rb") as f:
                payload = pickle.load(f)

            # If clinic name was saved, keep it (but don't crash if missing)
            self.clinic_name = payload.get("clinic_name", self.clinic_name)
            self.staff = payload.get("staff", [])
            self.patients = payload.get("patients", [])
        except Exception:
            # If file corrupted, don't crash
            self.staff = []
            self.patients = []

    # ---------- Add ----------
    def add_staff(self, staff_member: MedicalStaff) -> None:
        self.staff.append(staff_member)
        self.save_data()

    def add_patient(self, patient: Patient) -> None:
        self.patients.append(patient)
        self.save_data()

    # ---------- Search ----------
    def find_staff_by_name(self, name: str) -> Optional[MedicalStaff]:
        for s in self.staff:
            if s.name.lower() == name.lower():
                return s
        return None

    def find_patient_by_name(self, name: str) -> Optional[Patient]:
        for p in self.patients:
            if p.name.lower() == name.lower():
                return p
        return None

    # ---------- Display ----------
    def list_staff(self) -> list[str]:
        return [str(s) for s in self.staff]

    def list_patients(self) -> list[str]:
        return [str(p) for p in self.patients]

    # ---------- Nurse attends patient ----------
    def record_patient_attended(self, nurse_name: str) -> bool:
        staff_member = self.find_staff_by_name(nurse_name)
        if staff_member is None or not isinstance(staff_member, Nurse):
            return False
        staff_member.attend_patient()
        self.save_data()
        return True

    # ---------- Doctor expense ----------
    def record_doctor_expense(self, doctor_name: str, amount: float) -> bool:
        staff_member = self.find_staff_by_name(doctor_name)
        if staff_member is None or not isinstance(staff_member, Doctor):
            return False
        staff_member.record_expense(amount)
        self.save_data()
        return True

    # ---------- Requirement 3: Daily report ----------
    def daily_report(self) -> dict:
        nurses = [s for s in self.staff if isinstance(s, Nurse)]
        doctors = [s for s in self.staff if isinstance(s, Doctor)]

        total_staff = len(self.staff)
        nurse_count = len(nurses)
        doctor_count = len(doctors)

        total_patients_attended_today = sum(n.patients_attended_today for n in nurses)

        top_nurse_name = "None"
        if nurses:
            top_nurse = max(nurses, key=lambda n: n.patients_attended_today)
            if top_nurse.patients_attended_today > 0:
                top_nurse_name = top_nurse.name

        # Budget status: if there are multiple doctors, show the “worst” status.
        budget_status = "No doctor on shift"
        if doctors:
            any_exceeded = any(d.spent_today > d.shift_budget for d in doctors)
            if any_exceeded:
                budget_status = "EXCEEDED"
            else:
                budget_status = "Within limits"

        total_patient_count = len(self.patients)
        vip_count = sum(1 for p in self.patients if isinstance(p, VIPPatient))

        return {
            "clinic_name": self.clinic_name,
            "total_staff": total_staff,
            "nurse_count": nurse_count,
            "doctor_count": doctor_count,
            "patients_attended_today": total_patients_attended_today,
            "top_nurse": top_nurse_name,
            "budget_status": budget_status,
            "total_patients": total_patient_count,
            "vip_patients": vip_count,
        }
