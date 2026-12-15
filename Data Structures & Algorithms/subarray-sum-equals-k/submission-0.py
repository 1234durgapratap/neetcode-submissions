#using prefix sum in hash table CurrentSum
class Solution:
    def subarraySum(self, n: List[int], k: int) -> int:
        #storing prefix sum as {prefixsum : how many times}
        pfc={0:1}
        count=0
        cs=0
        for i in n:
            cs+=i
            count+=pfc.get(cs-k,0)
            pfc[cs]=pfc.get(cs,0)+1
        return count