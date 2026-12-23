class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:

        heap = [(-nums[i], i) for i in range(k)]
        heapq.heapify(heap)

        result = [-heap[0][0]]
        window_max = -heap[0][0]
        
        for right in range(k, len(nums)):

            new = nums[right]
            old = nums[right - k]

            heapq.heappush(heap, (-new, right))    

            if new > window_max:
                window_max = new
            elif old == window_max and old > new:
                num, index = heapq.heappop(heap)
                while index <= right -k:
                    num, index = heapq.heappop(heap)

                window_max = -num
                heapq.heappush(heap, (num, index))    
            
            result.append(window_max)

        return result

        