class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        n = len(nums)
        
        # Step 1: Place each number in its right index (e.g., 1 at index 0, 2 at index 1)
        for i in range(n):
            while 1 <= nums[i] <= n and nums[nums[i] - 1] != nums[i]:
                correct_idx = nums[i] - 1
                nums[i], nums[correct_idx] = nums[correct_idx], nums[i]
                
        # Step 2: Find the first index that doesn't hold (index + 1)
        for i in range(n):
            if nums[i] != i + 1:
                return i + 1
                
        # Step 3: If all 1..n are present, the missing number is n + 1
        return n + 1