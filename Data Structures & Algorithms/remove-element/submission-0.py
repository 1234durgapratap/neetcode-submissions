class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        i=0
        temp=nums.copy()
        for item in temp:
            if item==val:
                nums.remove(item)
            else:
                i+=1
        return i