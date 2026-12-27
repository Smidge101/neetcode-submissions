class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # Return the a list of groups where each group holds words with same letters
        # Duplicates, all lowercase, can be empty, list: 1-10k and letters: 0 to 100

        # [a] = [[a]], ["", "a"] = return [[""], ["a"]], ["nat", "tan", "hat"] = return [["nat", "tan"], ["hat"]]

        # hashMap1: key = letter, value = count, store it to the second hash_map
        # hash_map2: key : count, values: list of words
        # key = tuple(sorthashmap1)

        hash_map2 = {}
        list_ans = []

        for i in strs: #nat, tan
            hash_map1 = {} # t : 1, a : 1, n : 1
            for j in i: # t

                hash_map1[j] = hash_map1.get(j,0) + 1

            
            key = tuple(sorted(hash_map1.items())) 

            if key in hash_map2:
                hash_map2[key].append(i)

            else:
                hash_map2[key] = [i] # nat 
        

        return list(hash_map2.values())

    

            

        