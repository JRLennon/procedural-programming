class Student:
    def __init__(self, name, student_id):
        self.name = name
        self.student_id = student_id
        self.grades = []

    def add_grade(self, grade):
        self.grades.append(grade)

    def get_average(self):
        return sum(self.grades) / len(self.grades)

    def display_info(self):
        return f"Student: Name = {self.name}, ID = {self.student_id}, Average Grade = {self.get_average():.2f}"

student_1 = Student("Kevin", "s55930234")

student_1.add_grade(85)
student_1.add_grade(90)
student_1.add_grade(75)
student_1.add_grade(85)
print(student_1.display_info())