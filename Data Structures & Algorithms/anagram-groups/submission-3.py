"""
given:
- strs: List[str]
find:
- groupAnagrams -> List[List[str]]
soln:
- the idea is to have an array as a key
- and a list of strings that match the key as values
[1, 0, 1, ... ]:["cat", "tac"]
"""
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        result = defaultdict(list)
        for s in strs:
            key = [0 for i in range(26)]
            for c in s:
                key[ord(c) - ord("a")] += 1
            if result[tuple(key)]:
                result[tuple(key)].append(s)
            else:
                result[tuple(key)] = [s]
        return list(result.values())
            

            
