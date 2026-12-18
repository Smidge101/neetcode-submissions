class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        left = 1
        right = 1
        ans_list = []

        for i in nums:
            ans_list.append(left)
            left = left * i 
        for j in range(len(nums)-1, -1, -1):
            ans_list[j] = ans_list[j] * right
            right = right * nums[j]
        return ans_list

        