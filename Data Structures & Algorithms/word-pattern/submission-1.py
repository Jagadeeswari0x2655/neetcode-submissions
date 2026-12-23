class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        l=s.split()
        if len(pattern)==len(l):
            dict1={}
            for i in range(len(pattern)):
                if pattern[i] in dict1 and l[i] in dict1.values():
                        pass
                elif pattern[i] not in dict1 and l[i] not in dict1.values():
                    dict1[pattern[i]]=l[i]
                else:
                    return False
            return True
        else:
            return False

        