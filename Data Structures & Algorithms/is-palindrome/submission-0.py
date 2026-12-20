class Solution:
    def isPalindrome(self, s: str) -> bool:

        # 1) return true or false if taken out the spaces and symbols check if whats left stay the same backwards

        # 2) At least one char, 20000, all english regular keyboard char

        # 3) It could be made up of all nums ["121"] return true, [aaaaa] return true, [abab] = False

        # 4) "12!1"
        # - get rid of symbols and spaces

        # - for loop: append starting from the end of the to the new string.
        # -  return new string is equal the old

        # - Problem Time/Space O(n) 

        # New plan: go over the string, but skip the symbol and spaces, if not an alphabet, or num, if left != right return false, we stop left when right. 

        # 5) Code:
        # ".,A"

        s = s.lower()
         # ".,a"

        left = 0
         # "0"
        right = len(s) - 1
         # "2"

        while left < right :
            while s[left].isalnum() == False and left < right:
                left = left + 1
            while  s[right].isalnum() == False and left < right:
                right = right - 1

            if s[left] != s[right]:
                return False

        
            left = left + 1
            right = right - 1
        return True

        