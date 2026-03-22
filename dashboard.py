"""
dashboard.py
Purpose: Tkinter Daily Report Dashboard .
Group members: Hoang Long Tran - 8202730, Iftekar Ahmed - 8206348
Date: 23 February 2026
"""

import tkinter as tk

from manager import ClinicManager


def launch_dashboard(clinic: ClinicManager) -> None:
    report = clinic.daily_report()

    root = tk.Tk()
    root.title("Daily Report Dashboard")
    root.configure(bg="#eaf6ff")

    header = tk.Label(
        root,
        text="Daily Report Dashboard",
        font=("Arial", 18, "bold"),
        bg="#1e88e5",
        fg="white",
        padx=10,
        pady=10,
    )
    header.grid(row=0, column=0, columnspan=2, sticky="ew", pady=(0, 10))

    clinic_label = tk.Label(
        root,
        text=f"Clinic: {report['clinic_name']}",
        font=("Arial", 12, "bold"),
        bg="#eaf6ff",
        fg="#0d47a1",
    )
    clinic_label.grid(row=1, column=0, columnspan=2, sticky="w", padx=12, pady=(0, 10))

    def add_stat(row: int, title: str, key: str) -> None:
        tk.Label(root, text=title, font=("Arial", 11), bg="#eaf6ff", fg="#0b3d91").grid(
            row=row, column=0, sticky="w", padx=12, pady=6
        )
        value = tk.Label(root, text=str(report[key]), font=("Arial", 11, "bold"), bg="#eaf6ff", fg="#1b5e20")
        value.grid(row=row, column=1, sticky="w", padx=12, pady=6)

    add_stat(2, "Total staff:", "total_staff")
    add_stat(3, "Nurses:", "nurse_count")
    add_stat(4, "Doctors:", "doctor_count")
    add_stat(5, "Patients attended today:", "patients_attended_today")
    add_stat(6, "Top nurse:", "top_nurse")
    add_stat(7, "Budget status:", "budget_status")
    add_stat(8, "Total patients:", "total_patients")
    add_stat(9, "VIP patients:", "vip_patients")
    root.update_idletasks()
    root.deiconify()
    root.lift()
    root.focus_force()
    root.attributes("-topmost", True)
    root.after(200, lambda: root.attributes("-topmost", False))
    


    root.mainloop()
