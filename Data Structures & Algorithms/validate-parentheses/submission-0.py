class Solution:
    def isValid(self, s: str) -> bool:
        if len(s) % 2 != 0:
            return False

        hash_map = {
            "(" : ")",
            "[" : "]",
            "{" : "}",
        }

        lists = []

        for i in s:
            if i in hash_map:
                lists.append(i)
            else:
                if len(lists) == 0:
                    return False
                elif hash_map[lists[len(lists)-1]] == i:
                    lists.pop()
                else:
                    return False

        return len(lists) == 0

        