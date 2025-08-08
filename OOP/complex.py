class complex:
    def __init__(self,real,imag):
        self.real=real
        self.imag=imag

    def __str__(self):
        return(f"{self.real}+{self.imag}i")

    def __add__(self,other):
        realp=self.real+other.real
        imagp=self.imag+other.imag
        return complex(realp, imagp)

c1=complex(2,3)
c2=complex(6,5)
c3=c1.__add__(c2)
print(c3.__str__())

