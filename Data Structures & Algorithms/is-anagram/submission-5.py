class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s1, t1 = dict(), dict()

        for c in s:
            if c in s1:
                s1[c] += 1
            else:
                s1[c] = 1
        
        for c in t:
            if c in t1:
                t1[c] += 1
            else:
                t1[c] = 1
        

        if s1 == t1:
            return True
        else:
            return False