class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        ans=[0]*len(arr)
        maxs=-1
        for i in range(len(arr)-1,-1,-1):
            ans[i]=maxs
            if arr[i]>maxs:
                maxs=arr[i]
        return ans