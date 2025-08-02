"""
A B C D E...    
 A B C D 
  A B C
   A B
    A"""
n=int(input("enter the number :"))
s="A B C D E F G H I J K L M N O P Q R S T U V W X Y Z"
z=[]
c=n+n
a=0
while(c!=0):
    z.append(s[:c])
    c-=2
#print(z)
while(a!=n):
    b=" "
    print(b*(a+1),end="")
    print(z[a])
    a+=1
    
    