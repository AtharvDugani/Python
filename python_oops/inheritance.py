class base:
    def displaybase(self):
        print("this is base classs")

class base2:
    def displaybase2(self):
        print("this is base2 classs")

class child (base, base2):
    def displaychild(self):
        print("This is child class")

o1 = child()
o1.displaybase()
o1.displaychild()
o1.displaybase2()
