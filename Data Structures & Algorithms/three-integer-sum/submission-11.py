class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:

        nums.sort()
        result = []

        for i, num in enumerate(nums):

            if i > 0 and num == nums[i - 1]:
                continue

            target = -num
            left, right = i + 1, len(nums) - 1
            while left < right:
                if left == i or nums[left] + nums[right] < target:
                    left += 1
                elif right == i or nums[left] + nums[right] > target:
                    right -= 1
                else:
                    result.append([nums[left], num, nums[right]])
                    left += 1
                    right -= 1
                    while left < right and nums[left] == nums[left - 1]:
                        left += 1

        return result

        