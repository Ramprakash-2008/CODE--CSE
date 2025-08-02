a=["a","e","d","g","h","o"]
for i in range(0,len(a)):#range(0,6)
    if a[i] in "aeiouAEIOU":
        print(a[i],"is in the position of ",i,"in the list ")