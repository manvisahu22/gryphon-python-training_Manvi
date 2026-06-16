class employee:
    __salary=50000
    def increment(self):
        self.__salary+=10000
        print(f"salary increased:{self.__salary}")
    def deduct(self):
        self.__salary-=5000
        print(f"salary deducted:{self.__salary}")
    def get_salary(self):
        print(f"total salary:{self.__salary}")
e=employee()
e.get_salary()
e.increment()
e.deduct()
e.get_salary()