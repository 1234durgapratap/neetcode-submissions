#using in place updates, ans need to be in [1,n]
class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        n=len(nums)
        #setting the non-positive numbers to an out-of-range value
        for i in range(n):
            if nums[i]<=0:
                nums[i]=n+1
        #setting the val at the place of val to be negative indicating it exists
        for i in range(n):
            val=abs(nums[i])
            if 1<=val<=n:
                nums[val-1]=-abs(nums[val-1])
        #checking from 1 to n
        for i in range(n):
            if nums[i]>0:
                return i+1
        return n+1