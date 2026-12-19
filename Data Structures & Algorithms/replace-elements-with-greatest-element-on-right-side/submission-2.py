class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        ans=deque()
        maxs=-1
        for i in range(len(arr)-1,-1,-1):
            ans.appendleft(maxs)
            if arr[i]>maxs:
                maxs=arr[i]
        return list(ans)