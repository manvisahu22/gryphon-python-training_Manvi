class vehicle:
    def start(self):
        print("start vehicle")
    def stop(self):
        print("stop vehicle")
class bus(vehicle):
    def route(self):
        print("routes")
class bike(vehicle):
    def wheelie(self):
        print("wheels")
class car(vehicle):
    def music(self):
        print("play music")
b=bus()
b.route()
b.start()
b.stop()
bi=bike()
bi.start()
bi.stop()
bi.wheelie()
c=car()
c.music()
c.start()
c.stop()