This project is a simple Clinic Management System developed in Python. It allows users to manage clinic staff and patients through a terminal menu and a graphical dashboard.

The system supports different types of medical staff, including Nurses and Doctors, as well as Patients and VIP Patients. Each role has specific attributes and behaviours, implemented using object-oriented programming with class inheritance. For example, nurses can record the number of patients attended, while doctors track expenses against a shift budget. 

classes

Users can add staff or patients, search by name, record patient attendance, and generate a daily report. The report shows key statistics such as total staff, number of patients attended, VIP patient count, and doctor budget status. 

manager

The system also includes a Tkinter-based GUI dashboard that displays daily report information and allows refreshing the statistics visually. 

dashboard

Data is saved automatically using pickle persistence, ensuring information is retained between program runs.