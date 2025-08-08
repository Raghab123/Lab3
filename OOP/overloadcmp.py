class Box:
    def __init__(self,c,w):
        self.c=c
        self.w=w
    
    def __gt__(self,other):
        return(self.c if self.w>other.w else other.c)
    
b1=Box("red",120)
b2=Box("blue",90)
b3=b2>b1
print("Heavier is",b3)