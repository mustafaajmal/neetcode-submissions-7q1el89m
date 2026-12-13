class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hash_table = {}
        output = []
        curr_high_freq = 0
        curr_high_num = 0

        for num in nums:
            if num in hash_table:
                hash_table[num] += 1
            else:
                hash_table[num] = 1

        while k:
            curr_high_freq = 0
            curr_high_num = 0
            for num, freq in hash_table.items():
                if freq > curr_high_freq:
                    curr_high_freq = freq
                    curr_high_num = num
            output.append(curr_high_num)
            hash_table.pop(curr_high_num)
            k -= 1

        return output
            

