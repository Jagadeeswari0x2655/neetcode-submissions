class Solution:
    def findLucky(self, arr: List[int]) -> int:
        dict1={}
        for i in arr:
            if i in dict1:
                dict1[i] += 1
            else:
                dict1[i]=1
        res=-1
        for key,value in dict1.items():
            if key==value:
                res=value if value>res else res
        return res