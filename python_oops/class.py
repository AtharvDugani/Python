class Student:
    def __init__(self, name, rollno, marks):
        self.name = name
        self.rollno = rollno
        self.marks = marks

    def display(self):
        print("Name:", self.name)
        print("Roll No:", self.rollno)
        print("Marks:", self.marks)


# Creating objects
s1 = Student("Atharv", 101, 95)
s2 = Student("Tanaya", 102, 90)

# Calling methods
s1.display()
print()

s2.display()