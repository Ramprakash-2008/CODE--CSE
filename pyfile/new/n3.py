""" 
7
7 7
7 7 7
7 7 7 7
7 7 7 7 7
7 7 7 7 7 7
7 7 7 7 7 7 7
"""
n=int(input("enter the number :"))
m=int(input("enter the count :"))
p=0
t=[]
e=m-1
while(m!=0):
    p=p*10+n
    t.append(" ".join(str(p)))
    m-=1
for i in t:
    print(i)    
for j in range(e,-1,-1):
    print(t[j])