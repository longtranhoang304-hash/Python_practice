"""
classes.py
Purpose: Define staff & patient class hierarchies for the Clinic Management System.
Group members: Hoang Long Tran - 8202730 , Iftekar Ahmed - 8206348
Date: 23 February 2026
"""

from __future__ import annotations


class MedicalStaff:
    """Base class for all clinic staff."""

    def __init__(self, name: str, staff_id: str, hours_worked_today: float) -> None:
        self.name = name
        self.staff_id = staff_id
        self.hours_worked_today = hours_worked_today

    def __str__(self) -> str:
        return f"{self.__class__.__name__}: {self.name} (ID: {self.staff_id}, Hours: {self.hours_worked_today})"


class Nurse(MedicalStaff):
    """Nurse tracks how many patients they attended today."""

    def __init__(self, name: str, staff_id: str, hours_worked_today: float) -> None:
        super().__init__(name, staff_id, hours_worked_today)
        self.patients_attended_today = 0

    def attend_patient(self) -> None:
        """Record that the nurse attended one more patient."""
        self.patients_attended_today += 1

    def __str__(self) -> str:
        return (
            f"Nurse: {self.name} (ID: {self.staff_id}, Hours: {self.hours_worked_today}, "
            f"Attended today: {self.patients_attended_today})"
        )


class Doctor(MedicalStaff):
    """Doctor has an operational budget for the shift and can check spending vs budget."""

    def __init__(self, name: str, staff_id: str, hours_worked_today: float, shift_budget: float) -> None:
        super().__init__(name, staff_id, hours_worked_today)
        self.shift_budget = shift_budget
        self.spent_today = 0.0

    def check_within_budget(self, amount: float) -> bool:
        """Check if spending 'amount' would still be within budget."""
        return (self.spent_today + amount) <= self.shift_budget

    def record_expense(self, amount: float) -> None:
        """Record spending for today."""
        self.spent_today += amount

    def budget_status(self) -> str:
        """Return a friendly budget status string."""
        if self.spent_today <= self.shift_budget:
            return f"Within budget (${self.spent_today:.2f} / ${self.shift_budget:.2f})"
        return f"EXCEEDED (${self.spent_today:.2f} / ${self.shift_budget:.2f})"

    def __str__(self) -> str:
        return (
            f"Doctor: {self.name} (ID: {self.staff_id}, Hours: {self.hours_worked_today}, "
            f"Budget: ${self.shift_budget:.2f}, Spent: ${self.spent_today:.2f})"
        )


class Patient:
    """Base class for all patients."""

    def __init__(self, name: str, contact_detail: str) -> None:
        self.name = name
        self.contact_detail = contact_detail
        self.visits = 0

    def record_visit(self) -> None:
        """Record that the patient has visited."""
        self.visits += 1

    def priority(self) -> int:
        """
        Priority calculation (simple):
        Regular patients get priority equal to visits (more visits -> slightly higher priority).
        """
        return self.visits

    def __str__(self) -> str:
        return f"Patient: {self.name} (Contact: {self.contact_detail}, Visits: {self.visits}, Priority: {self.priority()})"


class VIPPatient(Patient):
    """VIP patient has a tier and higher priority than regular patients."""

    def __init__(self, name: str, contact_detail: str, tier: int) -> None:
        super().__init__(name, contact_detail)
        self.tier = tier

    def priority(self) -> int:
        """VIP priority: tier boosts priority strongly + visits."""
        return (self.tier * 10) + self.visits

    def __str__(self) -> str:
        return (
            f"VIPPatient: {self.name} (Contact: {self.contact_detail}, Visits: {self.visits}, "
            f"Tier: {self.tier}, Priority: {self.priority()})"
        )
