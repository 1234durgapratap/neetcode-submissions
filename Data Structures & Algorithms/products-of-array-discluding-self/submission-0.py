class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        l=len(nums)
        prefix=[1]*l
        suffix=[1]*l
        for i in range(1,l):
            prefix[i]=prefix[i-1]*nums[i-1]
        for i in range(l-2,-1,-1):
            suffix[i]=suffix[i+1]*nums[i+1]
        arr=[1]*l
        arr[0]=suffix[1]
        arr[l-1]=prefix[l-2]
        for i in range(l):
            arr[i]=prefix[i]*suffix[i]
        return arr