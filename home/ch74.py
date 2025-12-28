number = int(input("Enter a random number:"))
i= 2
j=0
while(i<number):
  
    if(number%i==0):
        j+=1
    i+=1

if(number==0):
        print("Entered numbe is not a prime number..")
elif(j==0):
        print("This is a prime number")
else:
       print("This is not a prime number..")