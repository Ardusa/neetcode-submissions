class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        stringMap = defaultdict(list)

        for string in strs:
            key = list(0 for _ in range(26))

            for char in string:
                pos = ord('z') - ord(char)
                key[pos] += 1
            
            stringMap[tuple(key)].append(string)

        
        return list(stringMap.values())