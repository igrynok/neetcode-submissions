class Solution:
    def characterReplacement(self, s: str, k: int) -> int:

        count = defaultdict(int)
        left, right = 0, 0
        max_len = 0

        while right < len(s):
            count[s[right]] += 1
            window = right - left + 1
            if window - max(count.values()) <= k:
                max_len = max(max_len, window)
            else:
                count[s[left]] -= 1
                left += 1
            right += 1


        return max_len