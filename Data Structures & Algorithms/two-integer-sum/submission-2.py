class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        map={}
        li=[]
        for i in range(len(nums)):
            j=target-nums[i]
            if  j in map.keys():
                li.append(map[j])
                li.append(i)
            else:
                map[nums[i]]=i
        return li