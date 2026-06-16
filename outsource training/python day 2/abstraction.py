from abc import ABC,abstractmethod
class payment(ABC):
    @abstractmethod
    def pay(self):
        pass
class gpay(payment):
    def pay(self):
        print("paid via gpay")
class cash(payment):
    def pay(self):
        print("paid via cash")
g=gpay()
g.pay()
c=cash()
c.pay()