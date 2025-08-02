"""
*****..
 ****
  ***
   **
    *
"""
n=int(input("enter the number :"))
s="*"
a=0
list=[]
for i in range(n,0,-1):
    list.append(s*(i))
while(a!=n):
    b=" "
    print(b*(a),end="")
    print(list[a])
    a+=1