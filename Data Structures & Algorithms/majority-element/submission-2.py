class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        d={}
        for i in nums:
            d[i]=d.get(i,0)+1
        max=0
        e=None
        for i in d:
            if d[i]>max:
                max=d[i]
                e=i
        return e
        
        