class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        nums_by_index = {
            nums[i]: i for i in range(len(nums))
        }
        for i in range(len(nums)):
            complement = target - nums[i]
            if complement in nums_by_index and nums_by_index[complement] != i:
                return [i, nums_by_index[complement]]
        return []
        