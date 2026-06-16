class animal:
    def breathe(self):
        print("animals breathes")
class dog(animal):
    def bark(self):
        print("dog barks")
class cat(animal):
    def meow(self):
        print("cat say meow")
class pet(dog, cat):
    def play(self):
        print("pet plays")
p=pet()
p.breathe()
p.bark()
p.meow()
p.play()