class calculator:
    def __init__(self, num):
        self.num=num
    @staticmethod
    def greet():
        print("Hello Everyone")
    def square(self):
        return self.num * self.num
    def cube(self):
        return self.num * self.num*self.num
    def roote(self):
        return self.num**0.5
n1=calculator(9)
n1.greet()
print(n1.square())
print(n1.cube())
print(n1.roote())