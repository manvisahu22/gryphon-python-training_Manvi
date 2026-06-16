class student:
    __marks=0

    def set_marks(marks):
        __marks=20
    def add_marks(marks):
        __marks+1
    def get_marks(self):
        print(self.__marks)
s=student()
s.set_marks()
s.add_marks()
s.get_marks()