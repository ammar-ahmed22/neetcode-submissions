class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        n = len(nums)
        num_by_idx = {}
        for i in range(n):
            num_by_idx[nums[i]] = i
        
        for i in range(n):
            complement = target - nums[i]
            if complement in num_by_idx and i != num_by_idx[complement]:
                return sorted([i, num_by_idx[complement]])
        return []