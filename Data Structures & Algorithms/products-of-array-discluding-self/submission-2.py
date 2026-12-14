class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        prefixes = [1]
        current = 1
        for num in nums:
            current *= num 
            prefixes.append(current)

        postfixes = [1]
        current = 1
        for num in reversed(nums):
            current *= num
            postfixes.append(current)

        return [postfixes[-2 - i] * prefixes[i] for i in range(len(nums))]
        