mark1 = int(input("Enter the mark of subject 1 : "))
mark2 = int(input("Enter the mark of subject 2 : "))
mark3 = int(input("Enter the mark of subject 3 : "))
high= int(input("From how many? :"))
avg1= (mark1*100)/high
avg2= (mark2*100)/high
avg3= (mark3*100)/high
avg = ((mark1+mark2+mark3)*100)/(high*3)
print("You got total", avg, "percentage.")
if(avg1>=33) and (avg2>=33) and (avg>=33)and (avg3>=33):
    print("You are passed all the way...")
else:
    print("Sorry! You are failed")