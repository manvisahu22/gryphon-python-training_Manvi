class school:
    def infrastructure(self):
        print("building")
class department(school):
    def department_name(self):
        print("computer science")
class classroom(department):
    def total_students(self):
        print("60")
c=classroom()
c.department_name()
c.infrastructure()
c.total_students()