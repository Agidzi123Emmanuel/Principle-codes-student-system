from student import Student
from file_manager import FileManager

class StudentManager:
    def __init__(self):
        self.file_manager = FileManager()
        self.students = []
        self.load_students()

    def load_students(self):
        data = self.file_manager.load_data()
        for item in data:
            student = Student(
                item['name'],
                item['age'],
                item['student_id'],
                item['course']
            )
            self.students.append(student)
    def save_students(self):
        data = [student.to_dict() for student in self.students]
        self.file_manager.save_data(data)

    def add_student(self):
        name = input("Enter name: ")
        age = input("Enter age: ")
        student_id = input("Enter ID: ")
        course = input("Enter course: ")

        student = Student(name, age, student_id, course)
        self.students.append(student)
        self.save_students()
        print("Student added successfully!")

    def view_students(self):
        if not self.students:
            print("No students found")
            return
        for student in self.students:
            print(student.display())

    def delete_student(self):
        student_id = input("Enter ID to delete: ")

        for student in self.students:
            if student.student_id == student_id:
                self.students.remove(student)
                self.save_students()
                print("Student deleted")
                return

        print("Student not found")

    def update_student(self):
        student_id = input("Enter ID to update: ")

        for student in self.students:
            if student.student_id == student_id:
                student._name = input("Enter new name: ")
                student._age = input("Enter new age: ")
                student.course = input("Enter new course: ")
                self.save_students()
                print("Student updated")
                return

        print("Student not found")