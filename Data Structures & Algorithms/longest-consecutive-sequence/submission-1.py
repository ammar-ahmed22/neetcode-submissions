class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        num_set = set(nums)
        largest = 0
        for num in nums:
            if num - 1 not in num_set:
                # start of sequence
                curr = num
                curr_length = 1
                while curr + 1 in num_set:
                    curr_length += 1
                    curr += 1
                largest = max(largest, curr_length)
        return largest
                
