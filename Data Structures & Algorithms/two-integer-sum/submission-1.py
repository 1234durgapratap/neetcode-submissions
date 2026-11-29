class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen={}
        j=-1
        for i in range(len(nums)):
            seen[nums[i]]=i
        for i in range(len(nums)):
            j= seen.get(target-nums[i],-1)
            if (j!=-1 and j!=i):
                return [i,j]
        return []