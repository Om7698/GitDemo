def remove(l, word):
    n=[]
    for item in l:
        if not(item==word):
            n.append(item.strip(word))
    return n



l=["Om","Monpara", "Ladu", "Khadu","du"]
word= input("Enter the name:")
print(remove(l,word))