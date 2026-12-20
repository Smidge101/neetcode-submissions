class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # 1: return num value 
        # 2: retunring one value, list can be be 1- 100,000, price 0-10,000, int, duplicate
        # 3: [1, 2, 5, 6] =  6 - 1 = 5; [6, 2, 3, 1] = 1; [4,4, 5, 6, 5, 1] = 2
        # 4: 
        # 5:

        {7,1,5,3,6,4}
        min_val = prices[0] 
        max_val = 0

        for i in prices:
            if i < min_val:
                min_val = i
            profit = i - min_val

            if profit > max_val:
                max_val = profit

        return max_val