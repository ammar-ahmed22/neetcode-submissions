class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        n = len(nums)  
        num_map = {}
        for i in range(n):
            num_map[nums[i]] = i
        
        for i in range(n):
            complement = target - nums[i]
            if complement in num_map and num_map[complement] != i:
                return sorted([num_map[complement], i])
            
        return []