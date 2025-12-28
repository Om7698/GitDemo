def stars(n):
    if(n==0):
        return
    print("*"*n)
    stars(n-1)
   
    




n= int(input("Enter the number that i will print that kind of stars in reverse order"))
stars(n)