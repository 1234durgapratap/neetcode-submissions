#usnig two pointers
class Solution:
    def reverseString(self, s: List[str]) -> None:
        l,r=0,len(s)-1
        for i in range(len(s)//2):
            s[r],s[l]=s[l],s[r]
            r-=1
            l+=1
        return
        