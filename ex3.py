class Device:
    def info(self):
        print("Generic Device.")
class Computer(Device):
    def info(self):
        print("Computer Device.")
class Laptop(Computer):
    def info(self):
        print("Laptop Device.")

o1 = Laptop()
o1.info()