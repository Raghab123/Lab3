import math
class Point:
    def __init__(self,x,y):
        self.x=x
        self.y=y
    def calculate_distance(self,obj):
        dx=self.x-obj.x
        dy=self.y-obj.y
        res=math.sqrt(pow(dx,2)+pow(dy,2))
        return res
    def __str__(self):
        return(f"({self.x},{self.y})")
    
p1=Point(2,3)
p2=Point(4,5)
distance=p1.calculate_distance(p2)
print(f"Point={p1.__str__()}")
print(f"Distance={distance}")