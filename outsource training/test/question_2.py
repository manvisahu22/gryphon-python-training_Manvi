from abc import ABC,abstractmethod
class vehicle(ABC):
    @abstractmethod
    def start(self):
        pass
    
    @abstractmethod
    def stop(self):
        pass

    @abstractmethod
    def fuel_type(self):
        pass
class car(vehicle):
    def start(self):
        print("car started")
    def fuel_type(self):
        print("petrol")
    def stop(self):
        print("car stopped")
class bike(vehicle):
    def start(self):
        print("bike started")
    def fuel_type(self):
        print("petrol")
    def stop(self):
        print("car stopped")
class tesla(vehicle):
    def start(self):
        print("tesla started")
    def fuel_type(self):
        print("electric")
    def stop(self):
        print("car stopped")
c=car()
c.start()
c.fuel_type()
c.stop()
b=bike()
b.start()
b.fuel_type()
b.stop()
t=tesla()
t.start()
t.fuel_type()
t.stop()