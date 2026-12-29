class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        d={}
        for i in strs:
            result=''.join(sorted(i))
            h=d.get(result,[])
            h.append(i)
            d[result]=h
        return list(d.values())