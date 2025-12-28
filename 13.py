
'''
the reuseable code to use 





'''
class Person: # class is structure of function.we will definite with objects. class is an instance of objects.it is always come with it and its name.
#1. Inheritance: extend the classes, there is parent or child classes.




    def __init__(self, name):
        self.name = name

    def greet(self):
        print("Hello, my name is", self.name)
p1= Person("Om") # Here p1 is object and we can write the name with class name.
p1.greet()