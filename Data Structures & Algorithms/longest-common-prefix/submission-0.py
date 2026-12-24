class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        if len(strs)==1:
            return str(strs[0])
        else:
            s=""
            for i in zip(*strs):
                if len(set(i))==1:
                    s=s+i[0]
                else:
                    break
            return s


        