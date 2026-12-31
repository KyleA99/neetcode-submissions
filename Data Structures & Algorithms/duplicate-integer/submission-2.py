class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        counting_set = set()

        for num in nums:
            if num not in counting_set:
                counting_set.add(num)
            else:
                return True
        
        return False