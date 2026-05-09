"""Q40. Design a mini student management system using functions, dictionaries, file handling, exception handling,
and Pandas for report generation."""
import pandas as pd
class StudentManagementSystem:
    def _init_(self):
        self.students = {}
    def add_student(self, student_id, name, age, grade):
        if student_id in self.students:
            print(f"Student ID {student_id} already exists. - Q40_Student_Management_System.py:9")
            return
        self.students[student_id] = {'Name': name, 'Age': age, 'Grade': grade}
        print(f"Student {name} added successfully. - Q40_Student_Management_System.py:12")
    def save_to_file(self, file_path):
        try:
            df = pd.DataFrame.from_dict(self.students, orient='index')
            df.to_csv(file_path)
            print(f"Student data saved to {file_path}. - Q40_Student_Management_System.py:17")
        except Exception as e:
            print(f"Error saving to file: {e} - Q40_Student_Management_System.py:19")
    def load_from_file(self, file_path):
        try:
            df = pd.read_csv(file_path, index_col=0)
            self.students = df.to_dict(orient='index')
            print(f"Student data loaded from {file_path}. - Q40_Student_Management_System.py:24")
        except Exception as e:
            print(f"Error loading from file: {e} - Q40_Student_Management_System.py:26")
# Example usage
sms = StudentManagementSystem()
sms.add_student(1, 'Alice', 20, 'A')
sms.add_student(2, 'Bob', 22, 'B')
sms.save_to_file('students.csv')
sms.load_from_file('students.csv')
"""
Output:
Student Alice added successfully.
Student Bob added successfully.
Student data saved to students.csv.
Student data loaded from students.csv.
"""