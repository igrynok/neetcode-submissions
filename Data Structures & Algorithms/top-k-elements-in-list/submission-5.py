class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        counts = Counter(nums)
        buckets = [[] for i in range(len(nums) + 1)]
        for num, freq in counts.items():
            buckets[freq].append(num)

        result = []
        for items in reversed(buckets):
            if len(result) < k:
                for item in items:
                    result.append(item)
            else:
                break

        return result




        