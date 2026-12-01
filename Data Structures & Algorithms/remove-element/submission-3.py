class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        i=0
        n=len(nums)
        while i<n:
            if nums[i]!=val:
                i+=1
            else:
                n-=1
                nums[i]=nums[n]
        return n