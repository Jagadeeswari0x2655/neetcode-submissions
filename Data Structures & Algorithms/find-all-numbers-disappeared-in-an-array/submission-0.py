class Solution:
    def findDisappearedNumbers(self, nums: List[int]) -> List[int]:
        l=[0]*(len(nums)+1)
        for i in nums:
            l[i] += 1
        rl=[x for x in range(1,len(l)) if l[x]==0]
        return rl