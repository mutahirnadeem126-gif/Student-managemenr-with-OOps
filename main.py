# Student Management & File Logger

class Student:
    def __init__(self,name,marks):
        self.name = name
        self.marks = marks
    def save_to_file(self):
        with open("records.txt", "a") as file:
            text = file.write(f"{self.name} - {self.marks}\n")
try:
    name = input("Enter your name:")
    marks = int(input("Enter your marks:"))

    s1 = Student(name, marks)
    s1.save_to_file()

    print("Student record saved successfully!")

except ValueError:
    print("Please enter valid numeric marks")