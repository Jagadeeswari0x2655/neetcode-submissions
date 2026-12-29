class Solution:
    def isArraySpecial(self, nums: List[int]) -> bool:
        if len(nums)==1:
            return True
        else:
            l=[]
            for i in range(len(nums)):
                s=0 if nums[i]%2==0 else 1
                l.append(s)
                if i!=0 and l[i-1]==l[i]:
                        return False
            return True