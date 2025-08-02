""" 
5
55
555
5555
55555
555555
5555555
55555555
555555555
5555555555        
55555555555       
"""
n=int(input("enter the number :"))
m=int(input("enter the count :"))
p=0
while(m!=0):
    p=p*10+n
    print(p)
    m-=1

