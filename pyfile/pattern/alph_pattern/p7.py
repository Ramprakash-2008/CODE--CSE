"""
ABCD..
 ABC
  AB
   A
"""
n=int(input("enter the number :"))
s="ABCDEFGHIJKLMNOPQRSTUVWXYZ"
z=[]
a=0
c=n
while(c!=0):
    z.append(s[:c])
    c-=1
#print(z)
while(a!=n):
    b=" "
    print(b*(a),end="")
    print(z[a])
    a+=1
    