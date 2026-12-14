class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        heshset = set()

        for n in nums:
            if n in heshset:
                return True
            heshset.add(n)
        return False