""" 
    *
   * *
  * * *
 * * * *
* * * * *...
"""
n=int(input("enter the number :"))
s="* "
list=[" ",]
for i in range(n,0,-1):
    list.append(s*(i))
while(n!=0):
    b=" "
    print(b*(n-1),end="")
    print(list[n])
    n-=1