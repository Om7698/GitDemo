import random

class train:
    def __init__(pok, name="NA", ticket=0000, seat=random.randint(100,200), choice=random.randint(1000,9999)):
        pok.name=name
        pok.ticket=int(ticket)
        pok.choice= choice
        pok.seat=seat
    def book_ticket(pok):
        print(f"You have succesfully booked your ticket with name {pok.name}")
        print(f"Your ticket number is {pok.choice}")
    def status(pok):
        print(f"{pok.ticket} You have confirmed ticket with the seat number is {pok.seat}")
    def information(pok):
        print("Our wide rail network is and all the train is on their route.")
p1=train("Om")
p1.book_ticket()

p2=train(ticket=4568)
p2.status()
p2.information()