n=int(input("enter the number:"))
print("\t\t\t",end="")
for i in range(1,n+1):
    print(i,end="\t")
print("\n")
print("\t\t",end="")
for j in range(8,n,-1):
    print(j,end="\t")
m=n+5
print("\n")
print("\t",end="")
for k in range(m,m+4):
    print(k,end="\t")
print("\n")
for p in range(16,m+3,-1):
    print(p,end="\t")