class grandfather:
    def money(self):
        print("grandfather owns 10000 money")
class father(grandfather):
    def car(self):
        print("owns BMW car")
class son(father):
    def bike(self):
        print("ninja")
s=son()
s.money()
s.car()
s.bike()