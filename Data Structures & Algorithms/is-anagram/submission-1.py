class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        u=list(s)
        v=list(t)
        u.sort()
        v.sort()
        w="".join(u)
        x="".join(v)
        if(w==x):
            return True 
        else:
            return False
        