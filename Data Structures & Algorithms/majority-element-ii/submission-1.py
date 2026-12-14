#using updated Boyer-Moore 
class Solution:
    def majorityElement(self, n: List[int]) -> List[int]:
        cf, cs, cff, cfs = None, None, 0, 0
        for i in n: 
            if cf == i : 
                cff += 1
            elif cs == i:
                cfs += 1
            elif cff == 0:
                cf = i
                cff = 1
            elif cfs == 0:
                cs = i
                cfs = 1
            else :
                cfs -= 1
                cff -= 1
        cfs, cff = 0, 0
        for i in n:
            if i == cf : cff += 1
            elif i == cs : cfs += 1
        res = []
        if cf is not None and cff>len(n)//3:
            res.append(cf)
        if cs is not None and cfs>len(n)//3:
            res.append(cs)
        return res