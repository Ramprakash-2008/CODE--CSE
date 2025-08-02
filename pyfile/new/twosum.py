class Solution:
    def twoSum(self, nums, target):
        for i in range(len(nums)):
            for j in range(i+1,len(nums)):
                if(nums[i]+nums[j]==target):
                    return i ,j
case1=Solution()    
case2=Solution()
case3=Solution()
r1=case1.twoSum([2,7,11,15],9)
r2=case2.twoSum([3,2,4],6)
r3=case3.twoSum([3,3],6)
print(r1,r2,r3)