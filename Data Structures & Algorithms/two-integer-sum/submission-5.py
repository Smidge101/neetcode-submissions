class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hash_map = {}
        target_val = 0

        for i, num in enumerate(nums):
            target_val = target - num

            if target_val in hash_map:
                return [hash_map[target_val], i]

            hash_map[num] = i

        return []
        