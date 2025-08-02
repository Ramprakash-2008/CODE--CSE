"""
     1 
        1 2 
       1 2 3 
      1 2 3 4 
     1 2 3 4 5 
      1 2 3 4 
       1 2 3 
        1 2 
         1 """
n=int(input("enter the number :"))
s="1 2 3 4 5 6 7 8 9 0"
z=[]
d=n
c=n+n
while(c!=0):
    z.append(s[:c])
    c-=2
#print(z)
while(n!=0):
    b=" "
    print(b*(n-1),end="")
    print(z[n-1])
    n-=1
a=1
while(a!=d):
    b=" "
    print(b*(a),end="")
    print(z[a])
    a+=1