class Student:
    def greet(self):
        print("Hello from", self.name)

student = Student()
student.name = "Koti"
student.age = 19

print(student.name, student.age)
student.greet()