class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        len_s = len(s)
        len_t = len(t)

        if len_s != len_t:
            return False

        hash_mapS = {}
        hash_mapT = {}

        for i in s:
            if i in hash_mapS:
                hash_mapS[i] = hash_mapS.get(i,0) + 1
            else:
                hash_mapS[i] = 1
        for j in t:
            if j in hash_mapT:
                hash_mapT[j] = hash_mapT.get(j,0) + 1
            else:
                hash_mapT[j] = 1

        return hash_mapS == hash_mapT
                