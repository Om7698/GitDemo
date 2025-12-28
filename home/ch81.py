def greatest(n1,n2, n3):
    if(n1>n2 and n1>n3):
        print("The greatest numbe is", n1)
    elif(n2>n1 and n2>n3):
        print("The greatest numbe is", n2)
    else:
        print("The greatest numbe is", n3)

n1 = int(input("enter a number 1 "))
n2 = int(input("enter a number 2 "))
n3 = int(input("enter a number 3 "))
greatest(n1, n2, n3)