class father:
    def property(self):
        print("father owns a house")
class mother:
    def cooking(self):
        print("mother cooks well")
class son(father, mother):
    def study(self):
        print("child study well")
s=son()
s.cooking()
s.property()
s.study()