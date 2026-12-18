class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hash_map = {}
        for i in nums:
            if i in hash_map:
                hash_map[i] = hash_map.get(i, 0) + 1
            else:
                hash_map[i] = 1

        list_s = sorted(hash_map, key=hash_map.get, reverse=True)

        list_fin = []
        for j in range(k):
            list_fin.append(list_s[j])
        return list_fin
        