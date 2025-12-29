class Vector_2d:
    def __init__(self, x, y):
        self.x=x
        self.y=y
    def vector(self):
        print(f"{self.x}i +{self.y}j")
class Vector_3d(Vector_2d):
    def __init__(self,x,y,z):
        super().__init__(x,y)
        self.z=z
    def vector3(self):
        print(f"The 3d Vector is {self.x}i + {self.y}j + {self.z}k")


v1= Vector_3d(3,0,9)
v1.vector3()               


