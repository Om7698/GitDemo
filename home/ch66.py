mark1 = int(input("Enter the mark of subject 1 : "))
mark2 = int(input("Enter the mark of subject 2 : "))
mark3 = int(input("Enter the mark of subject 3 : "))
high= int(input("From how many? :"))
avg=(100*(mark1+mark2+mark3))/(high*3)
if(avg >= 90):
    print("Your Grade is \"EX\"")
elif(avg >= 80):
    print("Your Grade is \"A\"")
elif(avg >= 70):
    print("Your Grade is \"B\"")
elif(avg >= 60):
    print("Your Grade is \"C\"")
elif(avg >= 50):
    print("Your Grade is \"D\"")
else:
    print("Your Grade is \"E\"")