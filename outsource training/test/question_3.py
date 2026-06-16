class father:
    def property(self):
        print("father is ameer")
    def business(self):
        print("father has a big business")
class son(father):
    def study(self):
        print("son studies")
class daughter(father):
    def dance(self):
        print("daughter dances")
class grandchild(son,daughter):
    def gaming(self):
        print("grandchild play games")
g=grandchild()
g.property()
g.business()
g.study()
g.dance()
g.gaming()
  