class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:

        count = Counter(s1)

        for i, ch in enumerate(s2):
            if ch in count and i + len(s1) <= len(s2):
                sub_count = Counter(s2[i:i + len(s1)])
                if count == sub_count:
                    return True
        return False