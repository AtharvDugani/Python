class Grandfather:
    def property(self):
        print("Grandfather owns land")


class Father(Grandfather):
    def house(self):
        print("Father owns a house")


class Son(Father):
    def bike(self):
        print("Son owns a bike")


s1 = Son()
s1.property()
s1.house()
s1.bike()