class Engine:
    def __init__(self,hp):
        self.hp=hp
    def __str__ (self):
        return self.hp

class Tire:
    def __init__ (self, size):
        self.size = size
    
    def __str__(self):
        return self.size


class Car:
    def __init__ (self, brand, model):
        self.brand = brand
        self.model = model
        self.engine = Engine(750)
        self.tires = [Tire(120) for i in range(4)]

    
c = Car("TATA","Sumo")
print(c)