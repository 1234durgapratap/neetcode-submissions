class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        c = Counter(nums)
        freq = c.most_common(k)
        return [digit for digit, _ in freq]