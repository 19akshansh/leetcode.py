class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {} # number: index

        for key, value in enumerate(nums):
            x = target - value

            if x in seen:
                return [seen[x], key]

            seen[value] = key