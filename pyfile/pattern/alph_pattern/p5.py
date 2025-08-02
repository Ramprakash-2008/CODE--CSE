"""
    A
   A B
  A B C
 A B C D
A B C D E    
 A B C D 
  A B C
   A B
    A"""
n=int(input("enter the number :"))
s="A B C D E F G H I J K L M N O P Q R S T U V W X Y Z"
z=[]
d=n
c=n+n
while(c!=0):
    z.append(s[c])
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