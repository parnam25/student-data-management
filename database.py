import sqlite3
from data_code import Student
class Database:
    def __init__(self, db_name="students.db"):
        self.conn = sqlite3.connect(db_name)
        self.cursor = self.conn.cursor()
        self.createTable()
    #creating the database table    
    def createTable(self):
        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            name TEXT,
            roll_number INTEGER PRIMARY KEY,
            branch TEXT,
            marks TEXT
        )
        """)
        self.conn.commit()
    #inserting new data
    def insert_in_table(self,student: Student):
        self.cursor.execute("""
        INSERT INTO students (name,roll_number, branch, marks)
        VALUES (?, ?, ?, ?)
        """, (Student.name,Student.rollno, Student.branch, str(Student.marks)))
        self.conn.commit()
    def fetch_all(self):
        self.cursor.execute("SELECT * FROM students")
        return self.cursor.fetchall()
     #selection and showing the database   
    def select_data(self):
        self.cursor.execute("SELECT * FROM students")
        return self.cursor.fetchall()
    #delete from database
    def delete_student(self, roll_number):
        self.cursor.execute("DELETE FROM students WHERE roll_number=?", (roll_number,))
        self.conn.commit()
    #method to close connection
    def close(self):
        self.conn.close()