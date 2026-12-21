class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        if len(s)>len(t):
            return False
        else:
            p=-1
            for i in s:
                if i in t[p+1:]:
                    p=t.find(i,p+1)
                else:
                    return False
            return True
                    