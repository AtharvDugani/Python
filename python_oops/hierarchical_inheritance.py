class Father:
    def house(self):
        print("Father owns a house")


class Son(Father):
    def bike(self):
        print("Son owns a bike")


class Daughter(Father):
    def car(self):
        print("Daughter owns a car")


s1 = Son()
d1 = Daughter()

s1.house()
s1.bike()

d1.house()
d1.car()