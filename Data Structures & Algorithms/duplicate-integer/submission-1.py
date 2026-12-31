class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        counting_list = set()

        for num in nums:
            if num not in counting_list:
                counting_list.add(num)
            else:
                return True
        
        return False