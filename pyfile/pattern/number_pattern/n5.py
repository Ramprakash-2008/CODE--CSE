"""
    5
   5 5
  5 5 5
 5 5 5 5
5 5 5 5 5
 5 5 5 5
  5 5 5
   5 5
    5
"""
n=int(input("enter the number :"))
m=int(input("enter the count :"))
p=0
t=[]
a,e,g=m,m,m-1
while(m!=0):
    p=p*10+n
    t.append(" ".join(str(p)))
    m-=1
#print(t)
#to print the gap between in numbers
"""for i in range(len(t)):
    print(*str(t[i]))    
   """ 

while(a!=0):
    b=" "
    print(b*(a-1),end="")
    print(t[e-a])
    a-=1
z=1
while(z!=e):
    f=" "
    print(f*(z),end="")
    print(t[g-z])
    z+=1