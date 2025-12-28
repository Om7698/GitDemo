class Vehicle:# class is structure of function.we will definite with objects. class is an instance of objects.it is always come with it and its name.
#1. Inheritance: extend the classes, there is parent or child classes.

    def start(self):
        print("Vehicle is starting")
class car(Vehicle):#this is child class
    def start(self):  #Override method if you same name two time in a class(parent) and child
        print("Car is starting.")
v1= Vehicle()
v1.start()
c1 = car()
c1.start()