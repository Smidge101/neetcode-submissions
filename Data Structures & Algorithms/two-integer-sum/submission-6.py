class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hash_map = {}
        total_val = 0

        for i in range(len(nums)):
            total_val = target - nums[i]

            if total_val in hash_map:
                return [hash_map[total_val], i]
            else:
                hash_map[nums[i]] = i
        
        return []
        