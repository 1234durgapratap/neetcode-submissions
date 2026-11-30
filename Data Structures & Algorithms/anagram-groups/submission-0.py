class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        ans=[]
        temp=[]
        temp_dict=defaultdict(list)
        for i,word in enumerate(strs):
            temp_dict["".join(sorted(word))].append(i)
        for item in temp_dict.values():
            ans.append([strs[i] for i in item])
        return ans