number=int(input("Enter a number: "))
factorial=1
for i in range(1, number+1):
    factorial *=i
    i+=1
print("The factorial of given number is ", factorial)