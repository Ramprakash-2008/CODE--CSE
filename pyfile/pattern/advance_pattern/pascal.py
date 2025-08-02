"""
    1
  1 2 1
 1 3 3 1   
1 4 6 4 1...
"""
def fact(n):
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result
n=int(input("enter the numbers :"))
list=[]
for a in range(n+1):
    s=""
    for i in range(a+1):
        b=fact(i)*fact(a-i)
        s+=(str(int(fact(a)/b)))
        s+=" "
    list.append(s)
#print(list)
e=n
while(n!=-1):
    d=" "
    print(d*(n),end="")
    print(list[e-(n)])
    n-=1