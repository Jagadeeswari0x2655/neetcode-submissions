class Solution:
    def canPlaceFlowers(self, flowerbed: List[int], n: int) -> bool:
        c=0
        m=len(flowerbed)
        if m>1:
            for i in range(m):
                if flowerbed[i]==0:
                    if i==0 and (flowerbed[i+1]==0):
                        flowerbed[i]=1
                        c += 1
                    elif i==(m-1) and flowerbed[i-1]==0:
                        flowerbed[i]=1
                        c += 1
                    elif ((i>0) and (i<m-1)) and (flowerbed[i+1]==flowerbed[i-1]==0):
                        flowerbed[i]=1
                        c += 1
        else:
            if flowerbed[0]==0:
                flowerbed[0]=1
                c += 1
        if c>=n:
            return True
        else:
            return False
