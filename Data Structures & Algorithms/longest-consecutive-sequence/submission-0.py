class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        num_map = { nums[i]: i for i in range(len(nums)) }
        
        # iterate over all nums, if no num before -> start of sequence, jump to next until sequence finished, update largest seen
        largest = 0
        for num in nums:
            if num - 1 not in num_map:
                # start of sequence
                curr = num
                curr_length = 1
                while curr + 1 in num_map:
                    curr += 1
                    curr_length += 1
                largest = max(largest, curr_length)
        return largest
        