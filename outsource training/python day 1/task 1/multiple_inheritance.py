class teacher:
    def teach(self):
        print("teaches student")
class principle:
    def manage_school(self):
        print("manages school")
class headteacher(teacher, principle):
    def take_assembly(self):
        print("takes assembly")
h=headteacher()
h.teach()
h.manage_school()
h.take_assembly()