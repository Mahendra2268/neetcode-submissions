class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        d={}
        for i in nums:
            d[i]=d.get(i,0)+1
        by_val_desc = dict(sorted(d.items(), key=lambda item: item[1], reverse=True))
        l=[]
        count=0
        for i in by_val_desc:
            l.append(i)
            count+=1
            if(count==k):
                break
        return l
