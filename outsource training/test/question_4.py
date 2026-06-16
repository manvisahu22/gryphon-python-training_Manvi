class UnderAgeError(Exception):
    pass
class InvalidAgeError(Exception):
    pass
class AgeVerification:
    def set_age(self, age):
        if age<0:
            raise ValueError("age can not be negetive")
        elif age<18:
            raise UnderAgeError("under age")
        elif age>100:
            raise InvalidAgeError("invalid age")
        else:
            print("valid age")
obj= AgeVerification()
try:
    age=int(input("enter age: "))
    obj.set_age(age)
except ValueError as e:
    print(e)
except UnderAgeError as e:
    print(e)
except InvalidAgeError as e:
    print(e)
finally:
    print("verification completed")