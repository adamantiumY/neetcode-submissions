class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        map_indices = {nums[i]: i for i in range(len(nums))}

        print(map_indices)

        for i in range(len(nums)):
            diff = target - nums[i]
            if diff in map_indices and map_indices[diff] != i:
                return [i, map_indices[diff]]


        # make a loop that iterates through nums using i, and try to find if target - nums[i]
        # is in the map_indices [key]