class Solution:
    def stringMatching(self, words: List[str]) -> List[str]:
        res=[]
        for i in range(len(words)):
            for j in range(len(words)):
                if i!=j and words[j].find(words[i])!=-1:
                    res.append(words[i])
                    break
        return res