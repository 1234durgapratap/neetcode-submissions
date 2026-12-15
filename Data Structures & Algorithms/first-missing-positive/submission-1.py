#using sort and then check from 1 to len(n)
class Solution:
    def firstMissingPositive(self, n: List[int]) -> int:
        n.sort()
        curr=1
        for i in n:
            if i<curr:
                continue
            elif curr==i:
                curr+=1
            else:
                break
        return curr
