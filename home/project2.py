import random
number= random.randint(1,100)
user=0
count=0
while user!=number:
    user=int(input("Guess a number between 1 to 100:"))

    if user>number:
        print("Smaller Number Please")
        count+=1

    elif user<number:
        print("Greater Number Please")
        count+=1
    else:
        count+=1
        print(f"You Selected number {number} in {count} attempt.")