a=input("enter a string :")
l=[]
for i in a:
    if i not in l:
        b=a.count(i)
        if i==" ":
            print("count of empty space is",b)
        else:
            print("count of",i,"is",b)    
        l.append(i)    