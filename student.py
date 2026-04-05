from person import Person

class Student(Person):
    def __init__(self, name, age, student_id, course):
        super().__init__(name, age)
        self.student_id = student_id
        self.course = course

    def display(self):
        return f"ID: {self.student_id}, {self.get_info()}, Course: {self.course}"

    def to_dict(self):
        return {
            "name": self.get_name(),
            "age": self.get_age(),
            "student_id": self.student_id,
            "course": self.course
        }