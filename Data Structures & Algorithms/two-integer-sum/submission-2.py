class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dict1={}
        l=[]
        for i in range(len(nums)):
            dict1.setdefault(nums[i],[]).append(i)
        for i in dict1:
            r=target-i
            if r in dict1 and r==i and len(dict1[i])>1:
                l.append(dict1[i][0])
                l.append(dict1[i][1])
                return l
            elif r in dict1 and r!=i:
                l.append(dict1[i][0])
                l.append(dict1[r][0])
                return l
        