class Solution:
    def numIdenticalPairs(self, nums: List[int]) -> int:
        dict1={}
        for i in range(len(nums)):
            if nums[i] in dict1:
                dict1[nums[i]].append(i)
            else:
                dict1[nums[i]]=[i]
        sum=0
        for i in dict1:
            l=len(dict1[i])
            sum += int((l*(l-1))/2)
        return sum