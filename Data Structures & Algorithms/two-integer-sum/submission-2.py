class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen={}
        for i,n in enumerate(nums):
            j=seen.get(target-n,-1)
            if j!=-1 :
                return [j,i]
            seen[n]=i
        return []