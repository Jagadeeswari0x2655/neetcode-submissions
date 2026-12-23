class Solution:
    def scoreOfString(self, s: str) -> int:
        rsum=0
        for i in range(0,len(s)-1):
            rsum += abs(ord(s[i])-ord(s[i+1]))
        return rsum