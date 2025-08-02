class twolist:
    def result(self,list1,list2):
        n3=[]
        for i in range(len(list1)):
            for j in range(len(list2)):
                if(i==j):
                    n3.append(list1[i]+list2[j])
        return n3
re=twolist()
a=re.result([1,2,3],[4,5,6])
print(a)