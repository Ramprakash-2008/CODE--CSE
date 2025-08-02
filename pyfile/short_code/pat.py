import sumofdig
n=int(input("enter a count :"))
m=int(input("enter a number :"))
num=[]
p=0
print("\n")
for i in range(n):
    p=p*10+m
    print(p,end=" ")
    num.append(p)
print("\t")    
#print(num)
q=[]
for i in num:
    q.append(sumofdig.sumOfDig(i))
#print(q)
for i in q:
    print(i,end=" ")
str="".join(map(str,q))
print("\t")
print(int(str))
