from data_code import Student
from database import Database

def menu():
    print("\n--- Student Data Management System ---")
    print("1. Add Student")
    print("2. View Students")
    print("3. Delete Student")
    print("4. Exit")

if __name__ == "__main__":
    db = Database()

    while True:
        menu()
        choice = input("Enter choice: ")

        if choice == "1":
            roll = int(input("Enter roll number: "))
            name = input("Enter name: ")
            branch = input("Enter branch: ")
            student = Student(name, roll, {}, branch)
            db.insert_student(student)
            print("Student added successfully!")

        elif choice == "2":
            students = db.fetch_all()
            for s in students:
                print(s)

        elif choice == "3":
            roll = int(input("Enter roll number to delete: "))
            db.delete_student(roll)
            print("Student deleted successfully!")

        elif choice == "4":
            db.close()
            break

        else:
            print("Invalid choice, try again!")
