class Solution:
    def targetIndices(self, nums: list[int], target: int) -> list[int]:
        nums.sort()
        result = []

        for index,value in enumerate(nums):
            if value == target:
                result .append(index)
        return result