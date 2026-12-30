class Solution:
    def isMonotonic(self, nums: List[int]) -> bool:
        if len(nums)==1:
            return True
        else:
            mi=1
            md=1
            n=len(nums)-1
            for i in range(n):
                if nums[i]>nums[i+1]:
                    mi=0
                if nums[i]<nums[i+1]:
                    md=0
            if mi==1 or md==1:
                return True
            if mi==0 and md==0:
                return False