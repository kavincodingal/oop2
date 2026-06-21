class rectangle:
    def __init__(self,l,w):
        self.l=l
        self.w=w
    def area(self):
        return self.l*self.w
r1=rectangle(10,5)
print(f"{r1.area()}")