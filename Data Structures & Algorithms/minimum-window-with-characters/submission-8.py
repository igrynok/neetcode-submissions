class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if t == "":
            return ""

        count_t = Counter(t)
        window = Counter()

        have, need = 0, len(count_t)
        left = 0

        res, res_len = [-1, -1], math.inf

        for right in range(len(s)):

            ch = s[right]
            window[ch] += 1

            if ch in count_t and window[ch] == count_t[ch]:
                have += 1

            while have == need:
                if right - left + 1 < res_len:
                    res = [left, right]
                    res_len = (right - left + 1)

                window[s[left]] -= 1
                if s[left] in count_t and window[s[left]] < count_t[s[left]]:
                    have -= 1
                left += 1

        return s[res[0]:res[1] + 1] if res_len != math.inf else ""

            










        