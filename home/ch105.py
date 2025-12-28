import random

class train:
    def __init__(self, name="NA", ticket=0000, seat=random.randint(100,200), choice=random.randint(1000,9999)):
        self.name=name
        self.ticket=int(ticket)
        self.choice= choice
        self.seat=seat
    def book_ticket(self):
        print(f"You have succesfully booked your ticket with name {self.name}")
        print(f"Your ticket number is {self.choice}")
    def status(self):
        print(f"{self.ticket} You have confirmed ticket with the seat number is {self.seat}")
    def information(self):
        print("Our wide rail network is and all the train is on their route.")
p1=train("Om")
p1.book_ticket()

p2=train(ticket=4568)
p2.status()
p2.information()