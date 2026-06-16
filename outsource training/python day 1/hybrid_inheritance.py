class grandfather:
    def money(self):
        print("grandfather owns 10000 money")
class father(grandfather):
    def car(self):
        print("owns BMW car")
class mother(grandfather):
    def cooking(self):
        print("mother cooks well")
class son(father,mother):
    def bike(self):
        print("ninja")
s=son()
s.money()
s.car()
s.bike()
s.cooking()