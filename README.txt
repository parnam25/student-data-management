Student Data Management System

A Python CLI application to manage student records using SQLite for persistent storage.
This project demonstrates Object-Oriented Programming (OOP), database integration, and menu-driven CLI design.

🚀 Features

Add new students with name, roll number, branch, and marks

View all stored students in the database

Update or delete student records

Marks stored as dictionary (subject → score) and saved in database as text

Persistent storage using SQLite (no external DB setup required)

Robust input validation and error handling

🛠 Tech Stack

Python 3.x

SQLite3 (built-in with Python)

OOP Concepts (Student class, Database class)

📂 Project Structure
data_management_system/
├── data_code.py      # Student class (OOP model)
├── database.py       # Database manager (CRUD with SQLite)
├── main.py           # CLI interface (menu-driven system)
├── requirements.txt  # Python version
└── README.md         # Documentation

▶️ How to Run

Clone this repository:

git clone https://github.com/<your-username>/data-management-system.git
cd data-management-system


Make sure you have Python 3.8+ installed.

Run the application:

python main.py

📖 Sample Usage
--- Student Data Management System ---
1. Add Student
2. View Students
3. Delete Student
4. Exit
Enter choice: 1
Enter roll number: 101
Enter name: Aman
Enter branch: CSE
Student added successfully!

💡 Learning Highlights

Practiced Object-Oriented Programming by designing modular classes

Integrated Python with SQLite for persistent data management

Built a menu-driven CLI tool with CRUD operations

Implemented error handling and validation

📜 License

This project is for learning and demonstration purposes. Feel free to use or modify.