class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        n = len(nums)
        # sort nums
        # for each number, binary search the numbers after to get to target
        nums.sort() # O(n log n)
        print(nums)
        result = []
        for i in range(n):
            curr = nums[i]
            if curr > 0:
                break # all numbers are positive after this, nothing can sum to 0
            
            # skip dupes for the first value
            if i > 0 and curr == nums[i - 1]:
                continue
            
            l, r = i + 1, n - 1
            while l < r:
                summed = curr + nums[l] + nums[r]
                if summed > 0:
                    # need a smaller number, move r
                    r -= 1
                elif summed < 0:
                    # need a larger number, move l
                    l += 1
                else:
                    result.append([curr, nums[l], nums[r]])
                    l += 1
                    r -= 1
                    # skip dupes for the second value (l)
                    while nums[l] == nums[l - 1] and l < r:
                        l += 1

        return result

