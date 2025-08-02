n=(int(input("enter the number:\t")))
p=(int(input("enter the digit count:\t")))
print("the armstrong numbers between given interval is ")
for i in range(1,n):
    rev=0
    org=i
    temp=0
    while(i!=0):
        temp=i%10
        rev+=temp**p
        i//=10
    if(org==rev and org!=1):
        print(org,end="\t")
    