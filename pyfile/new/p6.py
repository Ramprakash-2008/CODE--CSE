"""
    A
   AB
  ABC
 ABCD
ABCDE..."""
n=int(input("enter the number :"))
s="ABCDEFGHIJKLMNOPQRSTUVWXYZ"
z=[]
a=n
c=n
while(c!=0):
    z.append(s[:c])
    c-=1
#print(z)
while(a!=0):
    b=" "
    print(b*(a-1),end="")
    print(z[a-1])
    a-=1
    