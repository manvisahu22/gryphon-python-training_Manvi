class person:
    def walk(self):
        print("can walk")
    def talk(self):
        print("can talk")
class student(person):
    def study(self):
        print("can study")
    def attend_class(self):
        print("attends classes")
s=student()
s.study()
s.attend_class()
s.talk()
s.walk()