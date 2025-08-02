def fact(n):
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result
n=int(input("enter the numbers :"))
for a in range(n+1):
    for i in range(a+1):
        b=fact(i)*fact(a-i)
        print(int(fact(a)/b),end=" ")
    print(end="\t")
