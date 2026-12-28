class Solution:
    def getRow(self, rowIndex: int) -> List[int]:
        if rowIndex==0:
            return [1]
        elif rowIndex==1:
            return [1,1]
        else:
            a=[1,1]
            res=[1]
            for i in range(1,rowIndex):
                res=[1]
                for j in range(0,i):
                    res.append(a[j]+a[j+1])
                res.append(1)
                a=res.copy()
            return res