class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        max_heap = []
        hash_map = {}
        output = []

        for num in nums:
            if num in hash_map:
                hash_map[num] += 1
            else:
                hash_map[num] = 1

        for num, freq in hash_map.items():
            heapq.heappush(max_heap, (-freq, num))
        
        while k:
            number = heapq.heappop(max_heap)
            output.append(number[1])
            k -= 1

        return output
            