class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!=len(t):
            return False
        else:
            dict1={}
            for i in s:
                if i in dict1:
                    dict1[i] +=1
                else:
                    dict1[i]=1
            for i in t:
                if i in dict1:
                    dict1[i] -=1
                    if dict1[i]==0:
                        del dict1[i]
                else:
                    return False
            return True