class Father:
    def house(self):
        print("Father owns a house")


class Mother:
    def car(self):
        print("Mother owns a car")


class Child(Father, Mother):
    def bike(self):
        print("Child owns a bike")


c1 = Child()
c1.house()
c1.car()
c1.bike()