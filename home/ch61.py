number1 = int(input("Enter the Number 1 :"))
number2 = int(input("Enter the Number 2 :"))
number3 = int(input("Enter the Number 3 :"))
number4 = int(input("Enter the Number 4 :"))
if(number1>number2) and (number1>number3) and (number1>number4):
    print("The number 1 is greatest number you entered")
if(number2> number1 ) and (number2>number3) and (number2>number4):
    print("The number 2 is greatest number you entered")
if(number3>number2 ) and (number3>number1) and (number3>number4):
    print("The number 3 is greatest number you entered")
else:
    print("The number 4 is greatest number you entered")

print("Your programm is finish here.")