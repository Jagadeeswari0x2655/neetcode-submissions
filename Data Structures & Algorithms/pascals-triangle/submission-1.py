class Solution:
    def generate(self, numRows: int) -> List[List[int]]:
        rl=[]
        rl.append([1])
        if numRows==1:
            return rl
        rl.append([1,1])
        if numRows==2:
            return rl
        for i in range(1,numRows-1):
            l=[1]
            j=0
            while j<i:
                l.append(sum(rl[i][j:j+2]))
                j +=1
            l.append(1)
            rl.append(l)
        return rl
