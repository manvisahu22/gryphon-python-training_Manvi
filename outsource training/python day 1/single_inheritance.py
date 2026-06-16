class father:
    def property(self):
        print("father owns flat")
class son(father):
    def bike(self):
        print("son owns bike")
s=son()
s.bike()
s.property()