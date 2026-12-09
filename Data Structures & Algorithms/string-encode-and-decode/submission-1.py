class Solution:
    #lets do simple "str1"+"str2" = "str1+$+str2"
    def encode(self, strs: List[str]) -> str:
        secret=""
        for word in strs:
            secret= secret+word+"+$+"
        return secret
    def decode(self, s: str) -> List[str]:
        word=""
        ans=[]
        i=0
        while i<len(s):
            if s[i:i+3]=="+$+":
                ans.append(word)
                word=""
                i+=3
            else:
                word=word+s[i]
                i+=1
        return ans
            
