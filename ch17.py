#overloading operators
'''
we have only limited operaters and suppose we have to do work on that

method of overloading
* = why are we not sure about value (rvtr sign ex. *name)


'''
class Vector:
    def __init__ (self, a,b):
        self.a =a
        self.b =b
    def __str__(self):
        return 'Vector (%d, %d)' % (self.a, self.b)
    def __add__(self, other):
        return Vector(self.a+ other.a, self.b+other.b)
    
v1= Vector(2,10)
v2= Vector(5,-2)
v1.__add__()
