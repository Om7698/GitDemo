def table(n):
    for i in range(11):
        table = {n*i}
        print(f"{n}*{i}={table}")
        
n= int(input("Table of : "))
table(n)