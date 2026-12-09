"""
given:
- nums: List[int]
find:
- hasDuplicate -> bool
soln:
- two pointers
- edge cases:
    - empty array -> False
            or
    - array with one element -> False
"""

class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        if not nums or len(nums) <= 1:
            return False
        checked = set()
        for i in range(len(nums)): 
            if nums[i] in checked:
                return True
            checked.add(nums[i])
        return False
        
        