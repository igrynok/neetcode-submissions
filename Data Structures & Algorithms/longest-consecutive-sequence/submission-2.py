class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        nums_set = set(nums)
        longest = 0

        for num in nums_set:
            current = 1
            n = num
            if num - 1 not in nums_set:
                while n + 1 in nums_set:
                    n += 1
                    current += 1
                longest = max(longest, current)

        return longest
        