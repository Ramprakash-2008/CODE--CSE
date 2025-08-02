"""
A
AB
ABC
ABCD
ABCDE 
...."""
s=" ABCDEFGHIJKLMNOPQRSTUVWXYZ"
n=int(input("enter the number :"))
i=1
b=""
while(i<=n):
    b+=s[i]
    i+=1
a=len(b)
for i in range(1,a+1):
    print(b[:i],end="\n")
      