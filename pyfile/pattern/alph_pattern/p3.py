"""
    A
   A B
  A B C
 A B C D
A B C D E..."""
n=int(input("enter the number :"))
s="A B C D E F G H I J K L M N O P Q R S T U V W X Y Z"
z=[]
c=n+n
a=n
while(c!=0):
    z.append(s[:c])
    c-=2
#print(z)
while(a!=0):
    b=" "
    print(b*(a-1),end="")
    print(z[a-1])
    a-=1
    
    
    
    
    
