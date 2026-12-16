class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hash_map2 = {}

        for i in range(len(strs)):
            hash_map1 = {}
            for j in (strs[i]):
                if j in hash_map1:
                    hash_map1[j] = hash_map1.get(j,0) + 1
                else:
                    hash_map1[j] = 1

            key = tuple(sorted(hash_map1.items()))

            if key in hash_map2:
                hash_map2[key].append(strs[i])
            else:
                hash_map2[key] = [strs[i]]

        return list(hash_map2.values())
                
        