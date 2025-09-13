#Data Management System

class Student():
    def __init__(self,name,rollno,marks,branch):
        #initilazies the parameters of a student
        self.name = name
        self.rollno = rollno
        self.marks = {}
        self.branch = branch
    #methods to change the student info
    def chg_name(self,new_name):
        self.name = new_name
    def chg_rollno(self,new_rollno):
        self.rollno = new_rollno
    def chg_branch(self,new_branch):
        self.branch = new_branch
    # methods to manupilate the marks 
    def add_marks(self,subject,mark):
        self.marks[subject] = mark
    def delete_(self,subject):
        del self.marks[subject]
    #show_description
    def show_details(self):
        return f"Roll: {self.rollno}, Name: {self.name}, Branch: {self.branch}, Marks: {self.marks}"
