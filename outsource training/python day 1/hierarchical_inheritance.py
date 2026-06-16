class father:
    def property(self):
        print("father owns a house")
class son(father):
    def bike(self):
        print("owns a bike")
class daughter(father):
    def bags(self):
        print("daughter owns bags")
s=son()
s.bike()
s.property()
d=daughter()
d.bags()
d.property()