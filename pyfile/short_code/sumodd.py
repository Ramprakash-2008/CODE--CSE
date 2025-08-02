def odd_sum(n):
    m=n+n
    sum=0
    for i in range(1,m):
        if(i%2==1):
            sum+=i
    return sum
n=int(input("enter the end value :"))
print("the sum of ",n,"odd number is:",odd_sum(n))    