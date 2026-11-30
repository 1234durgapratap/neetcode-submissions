class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        result_dict=defaultdict(list)
        for i in strs:
            result_dict["".join(sorted(i))].append(i)
        return list(result_dict.values())