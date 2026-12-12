class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        if len(s) != len(t):
            return False

        hashcount_s = Counter(s)
        hashcount_t = Counter(t)
        
        return hashcount_s == hashcount_t
        