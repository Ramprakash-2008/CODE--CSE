class Solution:
    def findMedianSortedArrays(self,n1,n2):    
        n3=[]
        n3=sorted(n1+n2)
        median=0
        b=0
        print(len(n3))
        if len(n3) % 2 == 0:
            
            b=(n3[len(n3)//2 - 1] + n3[len(n3)//2])
            median = b / 2
            print("Median:", median)
            return median
        else: 
            median = n3[len(n3)//2]
            print("Median:", median)
            return median
c1=Solution()
c2=Solution()
a=c1.findMedianSortedArrays([1,3],[2])
b=c2.findMedianSortedArrays([1,2],[3,4])
print(a)
print(b)
