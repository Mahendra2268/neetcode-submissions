class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        s=set(nums)
        l=len(nums)- len(s)
        if(l>0):
            return True
        else:
            return False