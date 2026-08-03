class Student:
    def __init__(self, student_id, name, age, grade):
        self.student_id = student_id
        self.name = name
        self.age = age
        self.grade = grade

    def display_details(self):
        print("Student ID:", self.student_id)
        print("Name:", self.name)
        print("Age:", self.age)
        print("Grade:", self.grade)

    def study(self):
        print(self.name, "is studying.")
        print("-" * 30)

student1 = Student(101, "Sahil", 19, "A")
student2 = Student(102, "Rahul", 20, "B")
student3 = Student(103, "Priya", 18, "A+")

student1.display_details()
student1.study()

student2.display_details()
student2.study()

student3.display_details()
student3.study()