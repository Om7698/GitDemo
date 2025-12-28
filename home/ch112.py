class animals:
    def __init__(self, cat, dog, lion):
        self.cat=cat
        self.dog=dog
        self.lion=lion
    def bark(self):
        return "Mioun","Aohh","HMmm"
class pets(animals):
    def bark(self):
        super.__init__()

        return "Mioun", "Aohh"
class dogs(pets):
    def bark(self):
        super.__init__()
        return "Aohhh"
    
d1= dogs(12,13,14)
print(d1)