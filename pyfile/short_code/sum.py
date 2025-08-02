def even_list():
    sum=[]
    list=[1,2,3,4,3,6,9,8,10]
    for i in range(0,len(list)):
        if(list[i]%2==0):
            sum.append(list[i])
    return sum    
print("the list with even values only is",even_list())