#duck typing

class Duck:
    def sound(self):
        return "Duck, Duck!"
class Anotherbird:
    def sound(self):
        return "I am similar to a Duck"
def makeSound(duck):
    print(duck.sound())


duck= Duck()
anotherbird=Anotherbird()

makeSound(duck)
makeSound(anotherbird)