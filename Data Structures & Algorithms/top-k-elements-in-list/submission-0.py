class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count={}
        freq=[[] for i in range(len(nums)+1)]
        #storing the key and its occurances in the map/dict
        for i in range(len(nums)):
            count[nums[i]]=1+count.get(nums[i],0)
        #storing the list of numbers based on occurances(index of the freq)
        for key,value in count.items():
            freq[value].append(key)

        ans=[]
        #lets iterate through the list k times from last to first
        for i in range(len(nums),0,-1):
            for item in freq[i]:
                ans.append(item)
                if len(ans)==k:
                    return ans