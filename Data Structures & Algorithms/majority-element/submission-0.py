class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        temp=defaultdict(int)
        for item in nums:
            temp[item]+=1
        count= max(temp.values())
        for key,val in temp.items():
            if temp[key]==count:
                return key