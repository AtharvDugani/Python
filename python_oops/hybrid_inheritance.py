class Father:
    def house(self):
        print("Father owns a house")


class Mother:
    def car(self):
        print("Mother owns a car")


class Son(Father):
    def bike(self):
        print("Son owns a bike")


class Daughter(Father, Mother):
    def laptop(self):
        print("Daughter owns a laptop")


s1 = Son()
d1 = Daughter()

s1.house()
s1.bike()

d1.house()
d1.car()
d1.laptop()