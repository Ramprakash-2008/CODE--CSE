n=int(input("enter the number :\t"))
print("the three digit armstrong number  between 100 to ",n,"is \t")
for i in range(100,n):
    rev=0
    temp=0
    org=i
    while(i!=0):
        temp=i%10
        rev+=temp*temp*temp
        i//=10
    if(org==rev):
        print(org,end="\t")