# Parent class
class Student:
    def __init__(self, name, rollno):
        self.name = name
        self.rollno = rollno

    def display(self):
        print("Name:", self.name)
        print("Roll No:", self.rollno)


# Child class
class MeritStudent(Student):
    def grade(self, marks):
        if marks >= 85:
            print("Grade: A")
        elif marks >= 70:
            print("Grade: B")
        else:
            print("Grade: C")


# Creating object of child class
s1 = MeritStudent("Atharv", 101)

# Calling parent class method
s1.display()

# Calling child class method
s1.grade(95)