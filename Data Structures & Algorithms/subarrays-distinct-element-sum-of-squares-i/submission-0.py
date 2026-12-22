class Solution:
    def sumCounts(self, nums: List[int]) -> int:
        sum=0
        for i in range(0,len(nums)):
            myset=set()
            for j in range(i,len(nums)):
                myset.add(nums[j])
                sum=sum+(len(myset)**2)
        return sum