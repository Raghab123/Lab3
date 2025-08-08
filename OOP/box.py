class Box:
    def __init__(self,c,w):
        self.c=c
        self.w=w
    
    def __cmp__(self,other):
        return(self.c if self.w>other.w else other.c)
    
b1=Box("red",120)
b2=Box("blue",90)

print(b1.__cmp__(b2))