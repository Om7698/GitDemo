import random
choices=["Snake","Water","Gun"]


computer_count=0
users_count=0
for i in range(1,11):
    
    computer_choice= random.choice(choices)
    users = input("Enter your value: ")
    users= users.capitalize()

    if((users =="Snake" and computer_choice =="Gun") or (users =="Water" and computer_choice =="Snake") or (users =="Gun" and computer_choice =="Water")):
        computer_count+=1
        users_count+=0
    elif((users =="Gun" and computer_choice =="Snake") or (users =="Snake" and computer_choice =="Water") or (users =="Water" and computer_choice =="Gun")):
        computer_count+= 0
        users_count+=1
    elif not(users in choices):
        print("This is not allowed. Please choose only \'Snake, Water and Gun")
        continue
    else:
        computer_count+=0
        users_count+=0

    print(f"{computer_choice}\nComputer Score: {computer_count}\nYour Score: {users_count}")
if(users_count>computer_count):
    print(f"You Won This Game With {users_count} and Computer Has Only {computer_count} Points.")
elif(users_count<computer_count):
    print(f"Computer Won This Game With {computer_count} and You Have Only {users_count} Points.")
else:
    print("Match is draw..")


