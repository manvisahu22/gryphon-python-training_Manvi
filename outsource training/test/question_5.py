class AccountLockedError(Exception):
    pass
class loginsystem:
    def __init__(self):
        self.__password='hello123'
        self.__attempts=3
    def login(self, password):
        if self.__attempts ==0:
            raise AccountLockedError("account locked")
        if password==self.__password:
            print("login successfull")
        else:
            self.__attempts -=1
            print("wrong password")
            print("remaining attempts:",self.__attempts)

            if self.__attempts==0:
                raise AccountLockedError("account locked")
obj= loginsystem()
try:
    while True:
        pwd= input("enter password: ")
        obj.login(pwd)
except AccountLockedError as e:
    print(e)
finally:
    print("login process ended")