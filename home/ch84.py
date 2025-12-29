def sum(n):
    if(n==1):
        return 1
    else:
        return n+ sum(n-1)


n = int(input("Enter the number till that, it will sum up.."))
print("The number is {n} and sum is",sum(n))