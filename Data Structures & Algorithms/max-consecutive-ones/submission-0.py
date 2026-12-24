class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        maxi=0
        count=0
        for i in nums:
            if i==1:
                count +=1
            else:
                if maxi<count:
                    maxi=count
                count=0
        if maxi<count:
            maxi=count
        return maxi